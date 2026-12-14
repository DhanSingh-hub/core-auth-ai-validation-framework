# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-07364af586` · Filter `full-atl105` · Selection `{"network": ["NYCE"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:50:38.357026+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:50:39.607085+00:00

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
| Total scenarios / test cases | 75 / 187 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-D94CD207 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009789 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009790 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009791 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009792 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009793 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009794 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009795 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009796 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009797 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009798 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009799 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009800 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009801 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009802 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009803 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009804 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009805 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009806 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009807 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009808 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009809 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009810 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009811 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009812 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009813 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009814 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009815 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009816 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009817 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009679 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009680 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009681 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009682 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009683 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009684 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009685 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009686 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009687 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009688 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009689 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009690 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009691 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009692 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009693 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009694 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009695 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009696 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009697 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009698 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009699 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009700 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009701 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009702 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009703 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009704 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009706 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009707 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009708 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009709 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009867 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009869 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009870 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009710 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009711 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009712 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009713 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009714 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009715 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009716 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009717 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009718 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009719 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009720 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009721 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009722 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009723 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009724 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009725 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009726 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009727 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009728 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009729 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009730 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009731 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009732 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009733 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009734 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009736 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009737 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009738 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009739 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009866 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009871 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009818 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009819 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009820 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009821 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009822 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009823 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009824 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009825 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009826 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009827 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009828 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009829 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009830 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009831 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009832 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009833 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009834 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009835 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009836 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009837 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009838 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009839 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009840 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009841 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009842 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009843 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009844 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009845 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009846 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009740 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009741 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009742 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009743 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009744 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009745 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009746 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009747 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009748 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009749 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009750 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009751 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009752 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009753 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009754 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009755 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009756 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009757 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009758 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009759 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009760 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009761 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009762 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009763 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009764 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009765 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009766 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009768 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009769 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009770 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009771 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009772 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009773 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009774 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009775 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009776 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009777 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009778 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009779 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009780 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009781 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009782 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009783 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009784 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009785 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009786 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009787 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009788 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009859 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009860 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009861 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009847 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009848 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009849 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009851 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009852 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009853 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009865 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009868 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009862 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009863 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009864 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009855 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009856 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009858 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-D94CD207 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 NYCE PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009789** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009789 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009790** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009790 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009791** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009791 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009792** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009792 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009793** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009793 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009794** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009794 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009795** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009795 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009796** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009796 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009797** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009797 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009798** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009798 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009799** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009799 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009800** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009800 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009801** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009801 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009802** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009802 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009803** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009803 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009804** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009804 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009805** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009805 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-009806** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009806 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-009807** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009807 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009808** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009808 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009809** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009809 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-009810** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009810 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009811** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009811 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009812** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009812 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009813** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009813 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009814** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009814 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009815** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009815 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009816** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009816 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009817** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009817 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009679** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009679 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009680** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009680 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009681** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009681 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009682** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009682 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009683** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009683 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009684** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009684 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009685** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009685 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009686** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009686 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009687** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009687 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009688** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009688 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009689** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009689 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009690** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009690 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009691** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009691 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009692** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009692 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009693** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009693 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009694** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009694 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009695** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009695 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009696** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009696 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009697** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009697 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-009698** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009698 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-009699** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009699 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009700** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009700 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009701** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009701 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-009702** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009702 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009703** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009703 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009704** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009704 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009706** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009706 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009707** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009707 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009708** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009708 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009709** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009709 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009867** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009867 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009869** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009869 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009870** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-009870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009870 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009710** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009710 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009711** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009711 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009712** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009712 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009713** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009713 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009714** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009714 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009715** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009715 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009716** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009716 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009717** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009717 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009718** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009718 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009719** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009719 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009720** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009720 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009721** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009721 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009722** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009722 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009723** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009723 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009724** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009724 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009725** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009725 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009726** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009726 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009727** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009727 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-009728** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009728 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-009729** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009729 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009730** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009730 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009731** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009731 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-009732** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009732 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009733** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009733 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009734** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009734 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009736** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009736 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009737** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009737 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009738** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009738 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009739** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009739 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009866** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009866 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009871** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-009871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009871 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009818** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009818 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009819** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009819 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009820** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009820 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009821** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009821 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009822** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009822 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009823** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009823 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009824** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009824 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009825** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009825 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009826** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009826 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009827** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009827 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009828** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009828 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009829** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009829 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009830** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009830 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009831** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009831 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009832** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009832 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009833** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009833 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009834** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009834 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-009835** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009835 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-009836** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009836 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009837** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009837 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009838** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009838 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-009839** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009839 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009840** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009840 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009841** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009841 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009842** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009842 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009843** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009843 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009844** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009844 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009845** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009845 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009846** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-009846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009846 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009740** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009740 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009741** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009741 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009742** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009742 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009743** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009743 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009744** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009744 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009745** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009745 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009746** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009746 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009747** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009747 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009748** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009748 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009749** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009749 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009750** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009750 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009751** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009751 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009752** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009753** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009754** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009754 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009755** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009755 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009756** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009756 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009757** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009757 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009758** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009758 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009759** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009759 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-009760** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009760 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-009761** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009762** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009762 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-009763** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009763 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-009764** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009764 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009765** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009765 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009766** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009766 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009768** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009768 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009769** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009769 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009770** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009770 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009771** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009771 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009772** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009772 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009773** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009773 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009774** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009774 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009775** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009775 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009776** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009776 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009777** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009777 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009778** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009778 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009779** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009779 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009780** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009780 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009781** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009781 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009782** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009782 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009783** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009783 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009784** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009784 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009785** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009785 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009786** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009786 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009787** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009787 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009788** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-009788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009788 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009859** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-009859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009859 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009860** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-009860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009860 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009861** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-009861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009861 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009847** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-009847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009847 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009848** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-009848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009848 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009849** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-009849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009849 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009851** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-009851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009851 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009852** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-009852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009852 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009853** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-009853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009853 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009865** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-009865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009865 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009868** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-009868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009868 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009862** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback — TC-009862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009862 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009863** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback — TC-009863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009863 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009864** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback — TC-009864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009864 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009855** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-009855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009855 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-009856** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-009856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009856 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-009858** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-009858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-009858 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-009679`
- `TC-009680`
- `TC-009681`
- `TC-009682`
- `TC-009683`
- `TC-009684`
- `TC-009685`
- `TC-009686`
- `TC-009687`
- `TC-009688`
- `TC-009689`
- `TC-009690`
- `TC-009691`
- `TC-009692`
- `TC-009693`
- `TC-009694`
- `TC-009695`
- `TC-009696`
- `TC-009697`
- `TC-009698`
- `TC-009699`
- `TC-009700`
- `TC-009701`
- `TC-009702`
- `TC-009703`
- `TC-009704`
- `TC-009706`
- `TC-009707`
- `TC-009708`
- `TC-009709`
- `TC-009710`
- `TC-009711`
- `TC-009712`
- `TC-009713`
- `TC-009714`
- `TC-009715`
- `TC-009716`
- `TC-009717`
- `TC-009718`
- `TC-009719`
- `TC-009720`
- `TC-009721`
- `TC-009722`
- `TC-009723`
- `TC-009724`
- `TC-009725`
- `TC-009726`
- `TC-009727`
- `TC-009728`
- `TC-009729`
- `TC-009730`
- `TC-009731`
- `TC-009732`
- `TC-009733`
- `TC-009734`
- `TC-009736`
- `TC-009737`
- `TC-009738`
- `TC-009739`
- `TC-009740`
- `TC-009741`
- `TC-009742`
- `TC-009743`
- `TC-009744`
- `TC-009745`
- `TC-009746`
- `TC-009747`
- `TC-009748`
- `TC-009749`
- `TC-009750`
- `TC-009751`
- `TC-009752`
- `TC-009753`
- `TC-009754`
- `TC-009755`
- `TC-009756`
- `TC-009757`
- `TC-009758`
- `TC-009759`
- `TC-009760`
- `TC-009761`
- `TC-009762`
- `TC-009763`
- `TC-009764`
- `TC-009765`
- `TC-009766`
- `TC-009768`
- `TC-009769`
- `TC-009770`
- `TC-009771`
- `TC-009772`
- `TC-009773`
- `TC-009774`
- `TC-009775`
- `TC-009776`
- `TC-009777`
- `TC-009778`
- `TC-009779`
- `TC-009780`
- `TC-009781`
- `TC-009782`
- `TC-009783`
- `TC-009784`
- `TC-009785`
- `TC-009786`
- `TC-009787`
- `TC-009788`
- `TC-009789`
- `TC-009790`
- `TC-009791`
- `TC-009792`
- `TC-009793`
- `TC-009794`
- `TC-009795`
- `TC-009796`
- `TC-009797`
- `TC-009798`
- `TC-009799`
- `TC-009800`
- `TC-009801`
- `TC-009802`
- `TC-009803`
- `TC-009804`
- `TC-009805`
- `TC-009806`
- `TC-009807`
- `TC-009808`
- `TC-009809`
- `TC-009810`
- `TC-009811`
- `TC-009812`
- `TC-009813`
- `TC-009814`
- `TC-009815`
- `TC-009816`
- `TC-009817`
- `TC-009818`
- `TC-009819`
- `TC-009820`
- `TC-009821`
- `TC-009822`
- `TC-009823`
- `TC-009824`
- `TC-009825`
- `TC-009826`
- `TC-009827`
- `TC-009828`
- `TC-009829`
- `TC-009830`
- `TC-009831`
- `TC-009832`
- `TC-009833`
- `TC-009834`
- `TC-009835`
- `TC-009836`
- `TC-009837`
- `TC-009838`
- `TC-009839`
- `TC-009840`
- `TC-009841`
- `TC-009842`
- `TC-009843`
- `TC-009844`
- `TC-009845`
- `TC-009846`
- `TC-009847`
- `TC-009848`
- `TC-009849`
- `TC-009851`
- `TC-009852`
- `TC-009853`
- `TC-009855`
- `TC-009856`
- `TC-009858`
- `TC-009859`
- `TC-009860`
- `TC-009861`
- `TC-009862`
- `TC-009863`
- `TC-009864`
- `TC-009865`
- `TC-009866`
- `TC-009867`
- `TC-009868`
- `TC-009869`
- `TC-009870`
- `TC-009871`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
