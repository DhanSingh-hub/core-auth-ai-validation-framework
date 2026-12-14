# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-66e80a49fc` · Filter `full-atl105` · Selection `{"network": ["MAESTRO_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:17:51.015445+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:17:52.157148+00:00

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
| Total scenarios / test cases | 75 / 177 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-09732283 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013737 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013738 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013739 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013740 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013741 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013742 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013743 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013744 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013745 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013746 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013747 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013748 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013749 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013750 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013751 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013752 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013753 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013754 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013755 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013756 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013757 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013758 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013759 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013760 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013761 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013762 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013763 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013764 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013765 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013637 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013638 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013639 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013640 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013641 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013642 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013643 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013644 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013645 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013646 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013647 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013648 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013649 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013650 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013651 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013652 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013653 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013654 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013655 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013656 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013657 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013658 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013659 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013660 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013661 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013662 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013663 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013665 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013666 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013667 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013815 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013817 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013818 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013668 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013669 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013670 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013671 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013672 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013673 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013674 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013675 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013676 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013677 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013678 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013679 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013680 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013681 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013682 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013683 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013684 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013685 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013686 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013687 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013688 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013689 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013690 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013691 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013692 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013693 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013695 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013696 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013697 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013814 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013819 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013766 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013767 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013768 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013769 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013770 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013771 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013772 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013773 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013774 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013775 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013776 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013777 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013778 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013779 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013780 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013781 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013782 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013783 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013784 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013785 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013786 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013787 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013788 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013789 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013790 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013791 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013792 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013793 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013794 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013698 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013699 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013700 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013701 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013702 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013703 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013704 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013705 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013706 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013707 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013708 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013709 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013710 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013711 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013712 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013713 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013714 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013715 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013716 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013717 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013718 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013719 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013720 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013721 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013722 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013723 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013724 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013725 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013727 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013728 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013729 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013730 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013731 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013732 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013733 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013734 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013735 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013736 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013807 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013808 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013809 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013795 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013796 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013797 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013799 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013800 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013801 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013813 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013816 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013810 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013811 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013812 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013803 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013804 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013806 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-09732283 | BUYPASS ATL105 Maestro Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-09732283 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Maestro Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013737** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013737 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013738** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013738 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013739** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013739 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013740** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013740 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013741** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013741 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013742** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013742 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013743** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013743 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013744** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013744 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013745** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013745 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013746** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013746 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013747** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013747 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013748** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013748 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013749** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013749 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013750** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013750 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013751** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013751 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013752** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013753** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013754** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013754 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-013755** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013755 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-013756** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013756 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013757** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013757 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013758** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013758 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-013759** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013759 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013760** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013760 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013761** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013762** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013762 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013763** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013763 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013764** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013764 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013765** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013765 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013637** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013637 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013638** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013638 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013639** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013639 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013640** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013640 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013641** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013641 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013642** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013642 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013643** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013643 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013644** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013644 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013645** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013645 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013646** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013646 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013647** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013647 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013648** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013648 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013649** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013649 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013650** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013650 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013651** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013651 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013652** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013652 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013653** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013653 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013654** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013654 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013655** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013655 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013656** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013656 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-013657** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013657 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-013658** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013658 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013659** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013659 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013660** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013660 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-013661** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013661 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013662** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013662 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013663** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013663 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013665** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013665 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013666** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013666 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013667** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013667 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013815** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013815 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013817** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013817 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013818** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-013818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013818 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013668** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013668 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013669** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013669 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013670** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013670 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013671** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013671 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013672** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013672 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013673** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013673 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013674** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013674 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013675** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013675 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013676** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013676 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013677** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013677 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013678** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013678 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013679** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013679 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013680** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013680 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013681** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013681 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013682** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013682 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013683** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013683 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013684** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013684 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013685** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013685 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013686** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013686 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-013687** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013687 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-013688** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013688 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013689** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013689 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013690** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013690 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-013691** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013691 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013692** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013692 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013693** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013693 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013695** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013695 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013696** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013696 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013697** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013697 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013814** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013814 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013819** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-013819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013819 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013766** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013766 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013767** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013767 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013768** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013768 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013769** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013769 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013770** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013770 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013771** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013771 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013772** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013772 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013773** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013773 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013774** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013774 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013775** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013775 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013776** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013776 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013777** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013777 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013778** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013778 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013779** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013779 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013780** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013780 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013781** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013781 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013782** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013782 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013783** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013783 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-013784** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013784 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-013785** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013785 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013786** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013786 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013787** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013787 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-013788** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013788 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013789** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013789 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013790** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013790 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013791** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013791 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013792** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013792 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013793** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013793 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013794** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback — TC-013794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013794 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013698** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013698 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013699** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013699 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013700** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013700 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013701** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013701 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013702** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013702 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013703** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013703 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013704** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013704 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013705** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013705 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013706** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013706 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013707** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013707 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013708** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013708 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013709** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013709 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013710** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013710 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013711** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013711 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013712** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013712 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013713** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013713 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013714** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013714 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013715** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013715 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013716** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013716 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013717** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013717 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013718** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013718 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-013719** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013719 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-013720** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013720 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013721** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013721 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-013722** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013722 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-013723** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013723 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013724** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013724 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013725** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013725 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013727** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013727 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013728** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013728 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013729** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013729 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013730** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013730 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013731** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013731 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013732** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013732 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013733** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013733 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013734** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013734 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013735** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013735 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013736** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-013736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013736 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013807** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-013807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013807 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013808** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-013808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013808 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013809** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-013809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013809 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013795** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip — TC-013795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013795 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013796** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip — TC-013796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013796 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013797** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip — TC-013797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013797 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013799** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-013799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013799 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013800** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-013800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013800 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013801** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-013801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013801 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013813** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-013813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013813 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013816** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-013816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013816 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013810** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback — TC-013810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013810 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013811** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback — TC-013811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013811 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013812** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback — TC-013812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013812 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013803** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-013803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013803 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-013804** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-013804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013804 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-013806** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-013806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-013806 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-013637`
- `TC-013638`
- `TC-013639`
- `TC-013640`
- `TC-013641`
- `TC-013642`
- `TC-013643`
- `TC-013644`
- `TC-013645`
- `TC-013646`
- `TC-013647`
- `TC-013648`
- `TC-013649`
- `TC-013650`
- `TC-013651`
- `TC-013652`
- `TC-013653`
- `TC-013654`
- `TC-013655`
- `TC-013656`
- `TC-013657`
- `TC-013658`
- `TC-013659`
- `TC-013660`
- `TC-013661`
- `TC-013662`
- `TC-013663`
- `TC-013665`
- `TC-013666`
- `TC-013667`
- `TC-013668`
- `TC-013669`
- `TC-013670`
- `TC-013671`
- `TC-013672`
- `TC-013673`
- `TC-013674`
- `TC-013675`
- `TC-013676`
- `TC-013677`
- `TC-013678`
- `TC-013679`
- `TC-013680`
- `TC-013681`
- `TC-013682`
- `TC-013683`
- `TC-013684`
- `TC-013685`
- `TC-013686`
- `TC-013687`
- `TC-013688`
- `TC-013689`
- `TC-013690`
- `TC-013691`
- `TC-013692`
- `TC-013693`
- `TC-013695`
- `TC-013696`
- `TC-013697`
- `TC-013698`
- `TC-013699`
- `TC-013700`
- `TC-013701`
- `TC-013702`
- `TC-013703`
- `TC-013704`
- `TC-013705`
- `TC-013706`
- `TC-013707`
- `TC-013708`
- `TC-013709`
- `TC-013710`
- `TC-013711`
- `TC-013712`
- `TC-013713`
- `TC-013714`
- `TC-013715`
- `TC-013716`
- `TC-013717`
- `TC-013718`
- `TC-013719`
- `TC-013720`
- `TC-013721`
- `TC-013722`
- `TC-013723`
- `TC-013724`
- `TC-013725`
- `TC-013727`
- `TC-013728`
- `TC-013729`
- `TC-013730`
- `TC-013731`
- `TC-013732`
- `TC-013733`
- `TC-013734`
- `TC-013735`
- `TC-013736`
- `TC-013737`
- `TC-013738`
- `TC-013739`
- `TC-013740`
- `TC-013741`
- `TC-013742`
- `TC-013743`
- `TC-013744`
- `TC-013745`
- `TC-013746`
- `TC-013747`
- `TC-013748`
- `TC-013749`
- `TC-013750`
- `TC-013751`
- `TC-013752`
- `TC-013753`
- `TC-013754`
- `TC-013755`
- `TC-013756`
- `TC-013757`
- `TC-013758`
- `TC-013759`
- `TC-013760`
- `TC-013761`
- `TC-013762`
- `TC-013763`
- `TC-013764`
- `TC-013765`
- `TC-013766`
- `TC-013767`
- `TC-013768`
- `TC-013769`
- `TC-013770`
- `TC-013771`
- `TC-013772`
- `TC-013773`
- `TC-013774`
- `TC-013775`
- `TC-013776`
- `TC-013777`
- `TC-013778`
- `TC-013779`
- `TC-013780`
- `TC-013781`
- `TC-013782`
- `TC-013783`
- `TC-013784`
- `TC-013785`
- `TC-013786`
- `TC-013787`
- `TC-013788`
- `TC-013789`
- `TC-013790`
- `TC-013791`
- `TC-013792`
- `TC-013793`
- `TC-013794`
- `TC-013795`
- `TC-013796`
- `TC-013797`
- `TC-013799`
- `TC-013800`
- `TC-013801`
- `TC-013803`
- `TC-013804`
- `TC-013806`
- `TC-013807`
- `TC-013808`
- `TC-013809`
- `TC-013810`
- `TC-013811`
- `TC-013812`
- `TC-013813`
- `TC-013814`
- `TC-013815`
- `TC-013816`
- `TC-013817`
- `TC-013818`
- `TC-013819`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
