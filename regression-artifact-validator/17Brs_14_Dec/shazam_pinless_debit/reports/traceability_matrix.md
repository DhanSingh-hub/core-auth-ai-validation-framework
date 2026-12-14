# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-72556e3979` · Filter `pinless-cardtype-fix` · Selection `{"network": ["SHAZAM"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:28:28.616958+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:28:31.589603+00:00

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
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052659 |  | PASS | test_data/TD-TC-052659.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052661 |  | PASS | test_data/TD-TC-052661.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052662 |  | PASS | test_data/TD-TC-052662.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052663 |  | PASS | test_data/TD-TC-052663.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052665 |  | PASS | test_data/TD-TC-052665.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052666 |  | PASS | test_data/TD-TC-052666.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052670 |  | PASS | step 1: test_data/TD-TC-052670.step1.purchase.json; step 2: test_data/TD-TC-052670.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052671 |  | PASS | step 1: test_data/TD-TC-052671.step1.purchase.json; step 2: test_data/TD-TC-052671.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052672 |  | PASS | step 1: test_data/TD-TC-052672.step1.purchase.json; step 2: test_data/TD-TC-052672.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052673 |  | PASS | step 1: test_data/TD-TC-052673.step1.purchase.json; step 2: test_data/TD-TC-052673.step2.timeout-reversal.json; step 3: test_data/TD-TC-052673.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052674 |  | PASS | step 1: test_data/TD-TC-052674.step1.purchase.json; step 2: test_data/TD-TC-052674.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052675 |  | PASS | step 1: test_data/TD-TC-052675.step1.purchase.json; step 2: test_data/TD-TC-052675.step2.timeout-reversal.json; step 3: test_data/TD-TC-052675.step3.timeout-reversal.json; step 4: test_data/TD-TC-052675.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052676 |  | PASS | step 1: test_data/TD-TC-052676.step1.purchase.json; step 2: test_data/TD-TC-052676.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052678 |  | PASS | test_data/TD-TC-052678.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052679 |  | PASS | test_data/TD-TC-052679.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052680 |  | PASS | test_data/TD-TC-052680.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052582 |  | PASS | test_data/TD-TC-052582.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052583 |  | PASS | test_data/TD-TC-052583.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052584 |  | PASS | test_data/TD-TC-052584.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052585 |  | PASS | test_data/TD-TC-052585.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052586 |  | PASS | test_data/TD-TC-052586.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052587 |  | PASS | test_data/TD-TC-052587.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052588 |  | PASS | test_data/TD-TC-052588.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052589 |  | PASS | test_data/TD-TC-052589.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052590 |  | PASS | test_data/TD-TC-052590.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052591 |  | PASS | test_data/TD-TC-052591.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052592 |  | PASS | test_data/TD-TC-052592.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052593 |  | PASS | test_data/TD-TC-052593.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052594 |  | PASS | test_data/TD-TC-052594.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052595 |  | PASS | step 1: test_data/TD-TC-052595.step1.purchase.json; step 2: test_data/TD-TC-052595.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052596 |  | PASS | step 1: test_data/TD-TC-052596.step1.purchase.json; step 2: test_data/TD-TC-052596.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052597 |  | PASS | step 1: test_data/TD-TC-052597.step1.purchase.json; step 2: test_data/TD-TC-052597.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052598 |  | PASS | step 1: test_data/TD-TC-052598.step1.purchase.json; step 2: test_data/TD-TC-052598.step2.timeout-reversal.json; step 3: test_data/TD-TC-052598.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052599 |  | PASS | step 1: test_data/TD-TC-052599.step1.purchase.json; step 2: test_data/TD-TC-052599.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052600 |  | PASS | step 1: test_data/TD-TC-052600.step1.purchase.json; step 2: test_data/TD-TC-052600.step2.timeout-reversal.json; step 3: test_data/TD-TC-052600.step3.timeout-reversal.json; step 4: test_data/TD-TC-052600.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052601 |  | PASS | step 1: test_data/TD-TC-052601.step1.purchase.json; step 2: test_data/TD-TC-052601.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052602 |  | PASS | test_data/TD-TC-052602.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052604 |  | PASS | test_data/TD-TC-052604.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052605 |  | PASS | test_data/TD-TC-052605.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052721 |  | PASS | test_data/TD-TC-052721.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052723 |  | PASS | test_data/TD-TC-052723.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052724 |  | PASS | test_data/TD-TC-052724.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052606 |  | PASS | test_data/TD-TC-052606.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052607 |  | PASS | test_data/TD-TC-052607.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052608 |  | PASS | test_data/TD-TC-052608.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052609 |  | PASS | test_data/TD-TC-052609.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052610 |  | PASS | test_data/TD-TC-052610.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052611 |  | PASS | test_data/TD-TC-052611.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052612 |  | PASS | test_data/TD-TC-052612.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052613 |  | PASS | test_data/TD-TC-052613.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052614 |  | PASS | test_data/TD-TC-052614.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052615 |  | PASS | test_data/TD-TC-052615.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052616 |  | PASS | test_data/TD-TC-052616.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052617 |  | PASS | test_data/TD-TC-052617.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052618 |  | PASS | step 1: test_data/TD-TC-052618.step1.purchase.json; step 2: test_data/TD-TC-052618.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052619 |  | PASS | step 1: test_data/TD-TC-052619.step1.purchase.json; step 2: test_data/TD-TC-052619.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052620 |  | PASS | step 1: test_data/TD-TC-052620.step1.purchase.json; step 2: test_data/TD-TC-052620.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052621 |  | PASS | step 1: test_data/TD-TC-052621.step1.purchase.json; step 2: test_data/TD-TC-052621.step2.timeout-reversal.json; step 3: test_data/TD-TC-052621.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052622 |  | PASS | step 1: test_data/TD-TC-052622.step1.purchase.json; step 2: test_data/TD-TC-052622.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052623 |  | PASS | step 1: test_data/TD-TC-052623.step1.purchase.json; step 2: test_data/TD-TC-052623.step2.timeout-reversal.json; step 3: test_data/TD-TC-052623.step3.timeout-reversal.json; step 4: test_data/TD-TC-052623.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052624 |  | PASS | step 1: test_data/TD-TC-052624.step1.purchase.json; step 2: test_data/TD-TC-052624.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052625 |  | PASS | test_data/TD-TC-052625.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052627 |  | PASS | test_data/TD-TC-052627.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052628 |  | PASS | test_data/TD-TC-052628.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052720 |  | PASS | test_data/TD-TC-052720.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052725 |  | PASS | test_data/TD-TC-052725.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052681 |  | PASS | test_data/TD-TC-052681.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052683 |  | PASS | test_data/TD-TC-052683.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052684 |  | PASS | test_data/TD-TC-052684.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052685 |  | PASS | test_data/TD-TC-052685.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052687 |  | PASS | test_data/TD-TC-052687.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052688 |  | PASS | test_data/TD-TC-052688.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052692 |  | PASS | step 1: test_data/TD-TC-052692.step1.purchase.json; step 2: test_data/TD-TC-052692.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052693 |  | PASS | step 1: test_data/TD-TC-052693.step1.purchase.json; step 2: test_data/TD-TC-052693.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052694 |  | PASS | step 1: test_data/TD-TC-052694.step1.purchase.json; step 2: test_data/TD-TC-052694.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052695 |  | PASS | step 1: test_data/TD-TC-052695.step1.purchase.json; step 2: test_data/TD-TC-052695.step2.timeout-reversal.json; step 3: test_data/TD-TC-052695.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052696 |  | PASS | step 1: test_data/TD-TC-052696.step1.purchase.json; step 2: test_data/TD-TC-052696.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052697 |  | PASS | step 1: test_data/TD-TC-052697.step1.purchase.json; step 2: test_data/TD-TC-052697.step2.timeout-reversal.json; step 3: test_data/TD-TC-052697.step3.timeout-reversal.json; step 4: test_data/TD-TC-052697.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052698 |  | PASS | step 1: test_data/TD-TC-052698.step1.purchase.json; step 2: test_data/TD-TC-052698.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052700 |  | PASS | test_data/TD-TC-052700.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052701 |  | PASS | test_data/TD-TC-052701.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052702 |  | PASS | test_data/TD-TC-052702.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052629 |  | PASS | test_data/TD-TC-052629.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052630 |  | PASS | test_data/TD-TC-052630.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052631 |  | PASS | test_data/TD-TC-052631.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052632 |  | PASS | test_data/TD-TC-052632.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052633 |  | PASS | test_data/TD-TC-052633.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052635 |  | PASS | test_data/TD-TC-052635.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052636 |  | PASS | test_data/TD-TC-052636.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052640 |  | PASS | test_data/TD-TC-052640.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052641 |  | PASS | test_data/TD-TC-052641.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052642 |  | PASS | test_data/TD-TC-052642.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052643 |  | PASS | step 1: test_data/TD-TC-052643.step1.purchase.json; step 2: test_data/TD-TC-052643.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052644 |  | PASS | step 1: test_data/TD-TC-052644.step1.purchase.json; step 2: test_data/TD-TC-052644.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052645 |  | PASS | step 1: test_data/TD-TC-052645.step1.purchase.json; step 2: test_data/TD-TC-052645.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052646 |  | PASS | step 1: test_data/TD-TC-052646.step1.purchase.json; step 2: test_data/TD-TC-052646.step2.timeout-reversal.json; step 3: test_data/TD-TC-052646.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052647 |  | PASS | step 1: test_data/TD-TC-052647.step1.purchase.json; step 2: test_data/TD-TC-052647.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052648 |  | PASS | step 1: test_data/TD-TC-052648.step1.purchase.json; step 2: test_data/TD-TC-052648.step2.timeout-reversal.json; step 3: test_data/TD-TC-052648.step3.timeout-reversal.json; step 4: test_data/TD-TC-052648.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052649 |  | PASS | step 1: test_data/TD-TC-052649.step1.purchase.json; step 2: test_data/TD-TC-052649.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052652 |  | PASS | test_data/TD-TC-052652.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052653 |  | PASS | test_data/TD-TC-052653.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052654 |  | PASS | test_data/TD-TC-052654.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052655 |  | PASS | test_data/TD-TC-052655.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052656 |  | PASS | test_data/TD-TC-052656.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052657 |  | PASS | test_data/TD-TC-052657.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052658 |  | PASS | test_data/TD-TC-052658.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052713 |  | PASS | test_data/TD-TC-052713.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052714 |  | PASS | step 1: test_data/TD-TC-052714.step1.return.json; step 2: test_data/TD-TC-052714.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052715 |  | PASS | test_data/TD-TC-052715.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-052703 |  | PASS | test_data/TD-TC-052703.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-052704 |  | PASS | step 1: test_data/TD-TC-052704.step1.return.json; step 2: test_data/TD-TC-052704.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052706 |  | PASS | test_data/TD-TC-052706.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052707 |  | PASS | step 1: test_data/TD-TC-052707.step1.return.json; step 2: test_data/TD-TC-052707.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052719 |  | PASS | test_data/TD-TC-052719.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052722 |  | PASS | test_data/TD-TC-052722.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-052716 |  | PASS | test_data/TD-TC-052716.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-052717 |  | PASS | step 1: test_data/TD-TC-052717.step1.return.json; step 2: test_data/TD-TC-052717.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-052718 |  | PASS | test_data/TD-TC-052718.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-052709 |  | PASS | test_data/TD-TC-052709.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-052710 |  | PASS | step 1: test_data/TD-TC-052710.step1.return.json; step 2: test_data/TD-TC-052710.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-052712 |  | PASS | step 1: test_data/TD-TC-052712.step1.return.json; step 2: test_data/TD-TC-052712.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-DBC7BD07 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Shazam PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052659** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052659.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052661** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052661.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052662** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052662.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052663** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052663.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052665** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052665.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052666** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052666.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052670** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052670.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052670.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052670.step2.timeout-reversal.json`
  - **TC-052671** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052671.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052671.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052671.step2.timeout-reversal.json`
  - **TC-052672** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052672.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052672.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052672.step2.split-tender.json`
  - **TC-052673** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052673.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052673.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052673.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052673.step3.purchase.json`
  - **TC-052674** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052674.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052674.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052674.step2.timeout-reversal.json`
  - **TC-052675** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052675.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052675.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052675.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052675.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052675.step4.timeout-reversal.json`
  - **TC-052676** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052676.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052676.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052676.step2.totals.json`
  - **TC-052678** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052678.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052679** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052679.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052680** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052680.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052582** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052582.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052583** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052583.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052584** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052584.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052585** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052585.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052586** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052586.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052587** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052587.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052588** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052588.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052589** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052589.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052590** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052590.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052591** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052591.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052592** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052592.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052593** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052593.json` — 4 segments, 37 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052594** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052594.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052595** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052595.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052595.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052595.step2.timeout-reversal.json`
  - **TC-052596** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052596.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052596.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052596.step2.timeout-reversal.json`
  - **TC-052597** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052597.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052597.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052597.step2.split-tender.json`
  - **TC-052598** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052598.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052598.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052598.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052598.step3.purchase.json`
  - **TC-052599** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052599.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052599.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052599.step2.timeout-reversal.json`
  - **TC-052600** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052600.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052600.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052600.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052600.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052600.step4.timeout-reversal.json`
  - **TC-052601** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052601.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052601.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052601.step2.totals.json`
  - **TC-052602** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052602.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052604** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052604.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052605** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052605.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052721** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052721.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
  - **TC-052723** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052723.json` — 3 segments, 26 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052724** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052724.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052606** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052606.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052607** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052607.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052608** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052608.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052609** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052609.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052610** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052610.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052611** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052611.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052612** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052612.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052613** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052613.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052614** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052614.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052615** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052615.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052616** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052616.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052617** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052617.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052618** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052618.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052618.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052618.step2.timeout-reversal.json`
  - **TC-052619** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052619.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052619.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052619.step2.timeout-reversal.json`
  - **TC-052620** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052620.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052620.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052620.step2.split-tender.json`
  - **TC-052621** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052621.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052621.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052621.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052621.step3.purchase.json`
  - **TC-052622** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052622.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052622.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052622.step2.timeout-reversal.json`
  - **TC-052623** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052623.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052623.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052623.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052623.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052623.step4.timeout-reversal.json`
  - **TC-052624** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052624.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052624.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052624.step2.totals.json`
  - **TC-052625** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052625.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052627** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052627.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052628** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052628.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052720** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052720.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052725** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052725.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 06152514307` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052681** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052681.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052683** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052683.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052684** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052684.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052685** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052685.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052687** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052687.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052688** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052688.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052692** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052692.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052692.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052692.step2.timeout-reversal.json`
  - **TC-052693** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052693.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052693.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052693.step2.timeout-reversal.json`
  - **TC-052694** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052694.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052694.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052694.step2.split-tender.json`
  - **TC-052695** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052695.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052695.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052695.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052695.step3.purchase.json`
  - **TC-052696** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052696.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052696.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052696.step2.timeout-reversal.json`
  - **TC-052697** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052697.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052697.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052697.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052697.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052697.step4.timeout-reversal.json`
  - **TC-052698** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052698.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052698.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052698.step2.totals.json`
  - **TC-052700** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052700.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052701** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052701.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052702** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-052702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052702.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052629** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052629.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052630** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052630.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052631** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052631.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052632** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052632.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052633** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052633.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052635** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052635.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052636** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052636.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052640** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052640.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052641** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052641.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052642** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052642.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052643** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052643.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052643.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052643.step2.timeout-reversal.json`
  - **TC-052644** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052644.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052644.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052644.step2.timeout-reversal.json`
  - **TC-052645** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052645.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052645.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052645.step2.split-tender.json`
  - **TC-052646** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052646.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052646.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052646.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052646.step3.purchase.json`
  - **TC-052647** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052647.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052647.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052647.step2.timeout-reversal.json`
  - **TC-052648** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052648.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052648.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052648.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052648.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052648.step4.timeout-reversal.json`
  - **TC-052649** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052649.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052649.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052649.step2.totals.json`
  - **TC-052652** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052652.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052653** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052653.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052654** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052654.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052655** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052655.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052656** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052656.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052657** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052657.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052658** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052658.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052713** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052713.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052714** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052714.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052714.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052714.step2.totals.json`
  - **TC-052715** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052715.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052703** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip — TC-052703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052703.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052704** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip — TC-052704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052704.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052704.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052704.step2.totals.json`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052706** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052706.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052707** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052707.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052707.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052707.step2.totals.json`
  - **TC-052719** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052719.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
  - **TC-052722** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052722.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052716** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback — TC-052716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052716.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052717** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback — TC-052717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052717.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052717.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052717.step2.totals.json`
  - **TC-052718** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback — TC-052718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052718.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052709** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052709.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052710** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052710.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052710.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052710.step2.totals.json`
  - **TC-052712** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052712.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052712.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052712.step2.void-return.json`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
