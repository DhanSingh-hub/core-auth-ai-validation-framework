# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-f9836370e0` · Filter `full-atl105` · Selection `{"network": ["SHAZAM"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:50:05.608218+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:50:07.227255+00:00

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
| Total scenarios / test cases | 75 / 172 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-DBC7BD07 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018849 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018850 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018851 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018852 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018853 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018854 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018855 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018856 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018857 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018858 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018859 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018860 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018861 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018862 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018863 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018864 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018865 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018866 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018867 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018868 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018869 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018870 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018871 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018872 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018873 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018874 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018875 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018876 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018752 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018753 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018754 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018755 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018756 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018757 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018758 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018759 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018760 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018761 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018762 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018763 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018764 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018765 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018766 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018767 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018768 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018769 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018770 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018771 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018772 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018773 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018774 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018775 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018776 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018777 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018779 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018780 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018781 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018925 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018927 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018928 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018782 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018783 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018784 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018785 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018786 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018787 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018788 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018789 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018790 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018791 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018792 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018793 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018794 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018795 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018796 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018797 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018798 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018799 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018800 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018801 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018802 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018803 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018804 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018805 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018806 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018808 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018809 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018810 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018924 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018929 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018877 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018878 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018879 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018880 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018881 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018882 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018883 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018884 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018885 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018886 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018887 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018888 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018889 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018890 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018891 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018892 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018893 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018894 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018895 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018896 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018897 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018898 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018899 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018900 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018901 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018902 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018903 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018904 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018811 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018812 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018813 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018814 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018815 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018816 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018817 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018818 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018819 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018820 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018821 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018822 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018823 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018824 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018825 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018826 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018827 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018828 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018829 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018830 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018831 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018832 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018833 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018834 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018835 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018836 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018837 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018839 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018840 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018841 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018842 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018843 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018844 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018845 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018846 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018847 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018848 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018917 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018918 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018919 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018905 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018906 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018907 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018909 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018910 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018911 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018923 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018926 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018920 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018921 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018922 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018913 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018914 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018916 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DBC7BD07 | BUYPASS ATL105 Shazam PINless POS Debit | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-DBC7BD07 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Shazam PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018849** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018849 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018850** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018850 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018851** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018851 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018852** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018852 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018853** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018853 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018854** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018854 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018855** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018855 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018856** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018856 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018857** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018857 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018858** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018858 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018859** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018859 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018860** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018860 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018861** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018861 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018862** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018862 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018863** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018863 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018864** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018864 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018865** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018865 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-018866** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018866 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-018867** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018867 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018868** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018868 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018869** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018869 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-018870** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018870 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018871** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018871 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018872** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018872 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018873** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018873 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018874** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018874 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018875** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018875 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018876** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018876 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018752** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018753** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018754** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018754 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018755** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018755 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018756** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018756 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018757** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018757 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018758** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018758 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018759** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018759 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018760** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018760 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018761** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018762** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018762 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018763** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018763 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018764** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018764 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018765** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018765 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018766** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018766 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018767** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018767 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018768** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018768 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018769** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018769 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018770** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018770 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-018771** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018771 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-018772** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018772 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018773** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018773 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018774** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018774 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-018775** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018775 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018776** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018776 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018777** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018777 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018779** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018779 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018780** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018780 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018781** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018781 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018925** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018925 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018927** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018927 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018928** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-018928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018928 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018782** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018782 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018783** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018783 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018784** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018784 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018785** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018785 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018786** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018786 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018787** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018787 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018788** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018788 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018789** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018789 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018790** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018790 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018791** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018791 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018792** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018792 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018793** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018793 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018794** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018794 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018795** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018795 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018796** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018796 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018797** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018797 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018798** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018798 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018799** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018799 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-018800** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018800 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-018801** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018801 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018802** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018802 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018803** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018803 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-018804** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018804 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018805** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018805 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018806** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018806 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018808** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018808 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018809** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018809 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018810** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018810 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018924** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018924 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018929** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-018929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018929 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018877** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018877 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018878** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018878 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018879** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018879 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018880** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018880 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018881** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018881 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018882** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018882 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018883** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018883 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018884** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018884 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018885** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018885 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018886** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018886 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018887** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018887 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018888** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018888 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018889** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018889 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018890** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018890 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018891** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018891 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018892** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018892 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018893** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018893 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-018894** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018894 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-018895** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018895 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018896** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018896 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018897** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018897 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-018898** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018898 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018899** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018899 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018900** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018900 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018901** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018901 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018902** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018902 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018903** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018903 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018904** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback — TC-018904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018904 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018811** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018811 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018812** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018812 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018813** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018813 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018814** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018814 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018815** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018815 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018816** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018816 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018817** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018817 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018818** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018818 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018819** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018819 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018820** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018820 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018821** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018821 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018822** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018822 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018823** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018823 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018824** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018824 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018825** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018825 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018826** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018826 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018827** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018827 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018828** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018828 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018829** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018829 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018830** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018830 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-018831** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018831 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-018832** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018832 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018833** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018833 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-018834** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018834 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-018835** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018835 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018836** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018836 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018837** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018837 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018839** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018839 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018840** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018840 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018841** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018841 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018842** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018842 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018843** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018843 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018844** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018844 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018845** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018845 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018846** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018846 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018847** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018847 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018848** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-018848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018848 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018917** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-018917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018917 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018918** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-018918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018918 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018919** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-018919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018919 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018905** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip — TC-018905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018905 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018906** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip — TC-018906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018906 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018907** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip — TC-018907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018907 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018909** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-018909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018909 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018910** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-018910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018910 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018911** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-018911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018911 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018923** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-018923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018923 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018926** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-018926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018926 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018920** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback — TC-018920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018920 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018921** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback — TC-018921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018921 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018922** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback — TC-018922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018922 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018913** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe — TC-018913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018913 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-018914** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe — TC-018914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018914 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-018916** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe — TC-018916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-018916 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-018752`
- `TC-018753`
- `TC-018754`
- `TC-018755`
- `TC-018756`
- `TC-018757`
- `TC-018758`
- `TC-018759`
- `TC-018760`
- `TC-018761`
- `TC-018762`
- `TC-018763`
- `TC-018764`
- `TC-018765`
- `TC-018766`
- `TC-018767`
- `TC-018768`
- `TC-018769`
- `TC-018770`
- `TC-018771`
- `TC-018772`
- `TC-018773`
- `TC-018774`
- `TC-018775`
- `TC-018776`
- `TC-018777`
- `TC-018779`
- `TC-018780`
- `TC-018781`
- `TC-018782`
- `TC-018783`
- `TC-018784`
- `TC-018785`
- `TC-018786`
- `TC-018787`
- `TC-018788`
- `TC-018789`
- `TC-018790`
- `TC-018791`
- `TC-018792`
- `TC-018793`
- `TC-018794`
- `TC-018795`
- `TC-018796`
- `TC-018797`
- `TC-018798`
- `TC-018799`
- `TC-018800`
- `TC-018801`
- `TC-018802`
- `TC-018803`
- `TC-018804`
- `TC-018805`
- `TC-018806`
- `TC-018808`
- `TC-018809`
- `TC-018810`
- `TC-018811`
- `TC-018812`
- `TC-018813`
- `TC-018814`
- `TC-018815`
- `TC-018816`
- `TC-018817`
- `TC-018818`
- `TC-018819`
- `TC-018820`
- `TC-018821`
- `TC-018822`
- `TC-018823`
- `TC-018824`
- `TC-018825`
- `TC-018826`
- `TC-018827`
- `TC-018828`
- `TC-018829`
- `TC-018830`
- `TC-018831`
- `TC-018832`
- `TC-018833`
- `TC-018834`
- `TC-018835`
- `TC-018836`
- `TC-018837`
- `TC-018839`
- `TC-018840`
- `TC-018841`
- `TC-018842`
- `TC-018843`
- `TC-018844`
- `TC-018845`
- `TC-018846`
- `TC-018847`
- `TC-018848`
- `TC-018849`
- `TC-018850`
- `TC-018851`
- `TC-018852`
- `TC-018853`
- `TC-018854`
- `TC-018855`
- `TC-018856`
- `TC-018857`
- `TC-018858`
- `TC-018859`
- `TC-018860`
- `TC-018861`
- `TC-018862`
- `TC-018863`
- `TC-018864`
- `TC-018865`
- `TC-018866`
- `TC-018867`
- `TC-018868`
- `TC-018869`
- `TC-018870`
- `TC-018871`
- `TC-018872`
- `TC-018873`
- `TC-018874`
- `TC-018875`
- `TC-018876`
- `TC-018877`
- `TC-018878`
- `TC-018879`
- `TC-018880`
- `TC-018881`
- `TC-018882`
- `TC-018883`
- `TC-018884`
- `TC-018885`
- `TC-018886`
- `TC-018887`
- `TC-018888`
- `TC-018889`
- `TC-018890`
- `TC-018891`
- `TC-018892`
- `TC-018893`
- `TC-018894`
- `TC-018895`
- `TC-018896`
- `TC-018897`
- `TC-018898`
- `TC-018899`
- `TC-018900`
- `TC-018901`
- `TC-018902`
- `TC-018903`
- `TC-018904`
- `TC-018905`
- `TC-018906`
- `TC-018907`
- `TC-018909`
- `TC-018910`
- `TC-018911`
- `TC-018913`
- `TC-018914`
- `TC-018916`
- `TC-018917`
- `TC-018918`
- `TC-018919`
- `TC-018920`
- `TC-018921`
- `TC-018922`
- `TC-018923`
- `TC-018924`
- `TC-018925`
- `TC-018926`
- `TC-018927`
- `TC-018928`
- `TC-018929`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
