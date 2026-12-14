# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-e5df6e578f` · Filter `full-atl105` · Selection `{"network": ["ACCEL"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:37:47.643225+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:37:48.774582+00:00

## 1. Summary

| Metric | Value |
| --- | --- |
| Total business requirements | 1 |
| Requirements with ≥ 1 scenario | 1 |
| Requirements with ≥ 1 test case | 1 |
| Requirements fully traced to test data | 0 |
| Requirements not applicable (output-only element) | 0 |
| Requirement coverage | 100.0% |
| Full-chain coverage | 0.0% |
| Total scenarios / test cases | 75 / 179 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-A60B1F08 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007691 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007692 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007693 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007694 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007695 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007696 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007697 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007698 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007699 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007700 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007701 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007702 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007703 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007704 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007705 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007706 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007707 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007708 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007709 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007710 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007711 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007712 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007713 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007714 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007715 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007716 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007717 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007718 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007587 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007588 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007589 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007590 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007591 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007592 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007593 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007594 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007595 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007596 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007597 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007598 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007599 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007600 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007601 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007602 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007603 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007604 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007605 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007606 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007607 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007608 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007609 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007610 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007611 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007612 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007614 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007615 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007616 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007767 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007769 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007770 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007617 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007618 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007619 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007620 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007621 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007622 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007623 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007624 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007625 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007626 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007627 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007628 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007629 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007630 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007631 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007632 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007633 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007634 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007635 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007636 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007637 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007638 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007639 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007640 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007641 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007643 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007644 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007645 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007766 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007771 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007719 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007720 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007721 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007722 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007723 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007724 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007725 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007726 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007727 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007728 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007729 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007730 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007731 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007732 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007733 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007734 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007735 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007736 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007737 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007738 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007739 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007740 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007741 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007742 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007743 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007744 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007745 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007746 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007646 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007647 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007648 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007649 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007650 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007651 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007652 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007653 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007654 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007655 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007656 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007657 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007658 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007659 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007660 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007661 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007662 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007663 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007664 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007665 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007666 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007667 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007668 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007669 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007670 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007671 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007672 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007674 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007675 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007676 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007677 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007678 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007679 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007680 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007681 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007682 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007683 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007684 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007685 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007686 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007687 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007688 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007689 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007690 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007759 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007760 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007761 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007747 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007748 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007749 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007751 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007752 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007753 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007765 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007768 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007762 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007763 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007764 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007755 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007756 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007758 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-A60B1F08 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Accel PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007691** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007691 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007692** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007692 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007693** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007693 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007694** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007694 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007695** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007695 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007696** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007696 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007697** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007697 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007698** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007698 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007699** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007699 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007700** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007700 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007701** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007701 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007702** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007702 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007703** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007703 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007704** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007704 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007705** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007705 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007706** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007706 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007707** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007707 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-007708** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007708 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-007709** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007709 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007710** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007710 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007711** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007711 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-007712** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007712 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007713** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007713 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007714** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007714 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007715** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007715 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007716** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007716 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007717** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007717 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007718** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007718 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007587** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007587 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007588** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007588 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007589** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007589 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007590** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007590 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007591** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007592** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007592 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007593** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007593 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007594** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007594 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007595** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007595 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007596** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007596 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007597** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007597 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007598** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007598 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007599** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007599 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007600** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007600 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007601** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007601 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007602** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007602 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007603** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007603 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007604** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007604 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007605** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007605 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-007606** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007606 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-007607** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007607 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007608** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007608 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007609** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007609 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-007610** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007610 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007611** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007611 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007612** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007612 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007614** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007614 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007615** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007615 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007616** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007616 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007767** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007767 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007769** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007769 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007770** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-007770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007770 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007617** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007617 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007618** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007618 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007619** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007619 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007620** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007620 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007621** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007621 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007622** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007622 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007623** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007623 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007624** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007624 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007625** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007625 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007626** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007626 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007627** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007627 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007628** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007628 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007629** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007629 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007630** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007630 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007631** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007631 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007632** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007632 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007633** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007633 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007634** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007634 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-007635** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007635 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-007636** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007636 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007637** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007637 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007638** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007638 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-007639** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007639 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007640** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007640 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007641** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007641 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007643** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007643 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007644** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007644 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007645** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007645 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007766** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007766 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007771** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-007771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007771 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007719** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007719 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007720** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007720 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007721** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007721 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007722** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007722 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007723** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007723 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007724** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007724 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007725** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007725 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007726** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007726 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007727** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007727 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007728** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007728 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007729** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007729 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007730** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007730 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007731** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007731 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007732** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007732 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007733** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007733 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007734** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007734 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007735** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007735 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-007736** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007736 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-007737** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007737 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007738** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007738 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007739** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007739 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-007740** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007740 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007741** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007741 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007742** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007742 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007743** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007743 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007744** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007744 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007745** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007745 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007746** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-007746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007746 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007646** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007646 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007647** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007647 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007648** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007648 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007649** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007649 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007650** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007650 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007651** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007651 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007652** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007652 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007653** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007653 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007654** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007654 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007655** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007655 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007656** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007656 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007657** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007657 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007658** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007658 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007659** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007659 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007660** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007660 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007661** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007661 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007662** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007662 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007663** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007663 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007664** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007664 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007665** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007665 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-007666** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007666 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-007667** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007667 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007668** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007668 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-007669** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007669 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-007670** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007670 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007671** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007671 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007672** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007672 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007674** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007674 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007675** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007675 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007676** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007676 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007677** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007677 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007678** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007678 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007679** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007679 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007680** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007680 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007681** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007681 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007682** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007682 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007683** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007683 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007684** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007684 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007685** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007685 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007686** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007686 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007687** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007687 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007688** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007688 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007689** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007689 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007690** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-007690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007690 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007759** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-007759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007759 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007760** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-007760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007760 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007761** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-007761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007747** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip — TC-007747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007747 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007748** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip — TC-007748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007748 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007749** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip — TC-007749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007749 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007751** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-007751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007751 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007752** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-007752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007753** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-007753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007765** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-007765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007765 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007768** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-007768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007768 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007762** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback — TC-007762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007762 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007763** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback — TC-007763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007763 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007764** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback — TC-007764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007764 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007755** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe — TC-007755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007755 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-007756** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe — TC-007756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007756 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-007758** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe — TC-007758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-007758 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-007587`
- `TC-007588`
- `TC-007589`
- `TC-007590`
- `TC-007591`
- `TC-007592`
- `TC-007593`
- `TC-007594`
- `TC-007595`
- `TC-007596`
- `TC-007597`
- `TC-007598`
- `TC-007599`
- `TC-007600`
- `TC-007601`
- `TC-007602`
- `TC-007603`
- `TC-007604`
- `TC-007605`
- `TC-007606`
- `TC-007607`
- `TC-007608`
- `TC-007609`
- `TC-007610`
- `TC-007611`
- `TC-007612`
- `TC-007614`
- `TC-007615`
- `TC-007616`
- `TC-007617`
- `TC-007618`
- `TC-007619`
- `TC-007620`
- `TC-007621`
- `TC-007622`
- `TC-007623`
- `TC-007624`
- `TC-007625`
- `TC-007626`
- `TC-007627`
- `TC-007628`
- `TC-007629`
- `TC-007630`
- `TC-007631`
- `TC-007632`
- `TC-007633`
- `TC-007634`
- `TC-007635`
- `TC-007636`
- `TC-007637`
- `TC-007638`
- `TC-007639`
- `TC-007640`
- `TC-007641`
- `TC-007643`
- `TC-007644`
- `TC-007645`
- `TC-007646`
- `TC-007647`
- `TC-007648`
- `TC-007649`
- `TC-007650`
- `TC-007651`
- `TC-007652`
- `TC-007653`
- `TC-007654`
- `TC-007655`
- `TC-007656`
- `TC-007657`
- `TC-007658`
- `TC-007659`
- `TC-007660`
- `TC-007661`
- `TC-007662`
- `TC-007663`
- `TC-007664`
- `TC-007665`
- `TC-007666`
- `TC-007667`
- `TC-007668`
- `TC-007669`
- `TC-007670`
- `TC-007671`
- `TC-007672`
- `TC-007674`
- `TC-007675`
- `TC-007676`
- `TC-007677`
- `TC-007678`
- `TC-007679`
- `TC-007680`
- `TC-007681`
- `TC-007682`
- `TC-007683`
- `TC-007684`
- `TC-007685`
- `TC-007686`
- `TC-007687`
- `TC-007688`
- `TC-007689`
- `TC-007690`
- `TC-007691`
- `TC-007692`
- `TC-007693`
- `TC-007694`
- `TC-007695`
- `TC-007696`
- `TC-007697`
- `TC-007698`
- `TC-007699`
- `TC-007700`
- `TC-007701`
- `TC-007702`
- `TC-007703`
- `TC-007704`
- `TC-007705`
- `TC-007706`
- `TC-007707`
- `TC-007708`
- `TC-007709`
- `TC-007710`
- `TC-007711`
- `TC-007712`
- `TC-007713`
- `TC-007714`
- `TC-007715`
- `TC-007716`
- `TC-007717`
- `TC-007718`
- `TC-007719`
- `TC-007720`
- `TC-007721`
- `TC-007722`
- `TC-007723`
- `TC-007724`
- `TC-007725`
- `TC-007726`
- `TC-007727`
- `TC-007728`
- `TC-007729`
- `TC-007730`
- `TC-007731`
- `TC-007732`
- `TC-007733`
- `TC-007734`
- `TC-007735`
- `TC-007736`
- `TC-007737`
- `TC-007738`
- `TC-007739`
- `TC-007740`
- `TC-007741`
- `TC-007742`
- `TC-007743`
- `TC-007744`
- `TC-007745`
- `TC-007746`
- `TC-007747`
- `TC-007748`
- `TC-007749`
- `TC-007751`
- `TC-007752`
- `TC-007753`
- `TC-007755`
- `TC-007756`
- `TC-007758`
- `TC-007759`
- `TC-007760`
- `TC-007761`
- `TC-007762`
- `TC-007763`
- `TC-007764`
- `TC-007765`
- `TC-007766`
- `TC-007767`
- `TC-007768`
- `TC-007769`
- `TC-007770`
- `TC-007771`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
