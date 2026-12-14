# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-09175505a5` · Filter `full-atl105` · Selection `{"network": ["CREDIT_UNION_24_FID"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:07:25.808382+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:07:26.940351+00:00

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
| Total scenarios / test cases | 30 / 75 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-FEC625B1 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020776 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020777 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020778 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020779 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020780 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020781 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020782 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020783 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020784 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020785 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020786 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020787 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020788 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020789 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020790 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020791 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020792 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020793 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020794 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020795 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020796 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020797 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020798 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020799 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020800 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020801 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020802 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020803 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020814 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020738 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020739 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020740 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020741 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020742 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020743 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020744 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020745 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020746 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020747 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020748 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020749 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020750 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020751 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020752 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020753 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020754 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020755 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020756 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020757 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020758 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020759 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020760 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020761 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020762 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020763 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020764 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020766 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020767 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020768 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020769 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020770 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020771 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020772 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020773 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020774 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020775 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020812 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020813 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020808 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020809 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020810 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020804 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020805 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020807 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020811 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-FEC625B1 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Credit Union 24-FID PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020776** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020776 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020777** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020777 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020778** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020778 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020779** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020779 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020780** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020780 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020781** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020781 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020782** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020782 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020783** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020783 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020784** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020784 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020785** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020785 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020786** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020786 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020787** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020787 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020788** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020788 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020789** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020789 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020790** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020790 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020791** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020791 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020792** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020792 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-020793** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020793 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-020794** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020794 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020795** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020795 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020796** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020796 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-020797** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020797 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-020798** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020798 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020799** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020799 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020800** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020800 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020801** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020801 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020802** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020802 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020803** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020803 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020814** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020814 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020738** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020738 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020739** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020739 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020740** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020740 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020741** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020741 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020742** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020742 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020743** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020743 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020744** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020744 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020745** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020745 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020746** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020746 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020747** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020747 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020748** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020748 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020749** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020749 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020750** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020750 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020751** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020751 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020752** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020753** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020754** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020754 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020755** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020755 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020756** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020756 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020757** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020757 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-020758** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020758 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-020759** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020759 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020760** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020760 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-020761** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-020762** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020762 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-020763** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020763 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020764** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020764 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020766** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020766 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020767** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020767 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020768** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020768 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020769** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020769 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020770** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020770 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020771** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020771 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020772** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020772 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020773** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020773 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020774** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020774 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020775** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020775 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020812** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020812 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020813** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-020813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020813 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020808** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-020808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020808 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020809** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-020809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020809 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-020810** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-020810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020810 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020804** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-020804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020804 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-020805** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-020805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020805 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-020807** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-020807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020807 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-020811** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-020811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-020811 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-020738`
- `TC-020739`
- `TC-020740`
- `TC-020741`
- `TC-020742`
- `TC-020743`
- `TC-020744`
- `TC-020745`
- `TC-020746`
- `TC-020747`
- `TC-020748`
- `TC-020749`
- `TC-020750`
- `TC-020751`
- `TC-020752`
- `TC-020753`
- `TC-020754`
- `TC-020755`
- `TC-020756`
- `TC-020757`
- `TC-020758`
- `TC-020759`
- `TC-020760`
- `TC-020761`
- `TC-020762`
- `TC-020763`
- `TC-020764`
- `TC-020766`
- `TC-020767`
- `TC-020768`
- `TC-020769`
- `TC-020770`
- `TC-020771`
- `TC-020772`
- `TC-020773`
- `TC-020774`
- `TC-020775`
- `TC-020776`
- `TC-020777`
- `TC-020778`
- `TC-020779`
- `TC-020780`
- `TC-020781`
- `TC-020782`
- `TC-020783`
- `TC-020784`
- `TC-020785`
- `TC-020786`
- `TC-020787`
- `TC-020788`
- `TC-020789`
- `TC-020790`
- `TC-020791`
- `TC-020792`
- `TC-020793`
- `TC-020794`
- `TC-020795`
- `TC-020796`
- `TC-020797`
- `TC-020798`
- `TC-020799`
- `TC-020800`
- `TC-020801`
- `TC-020802`
- `TC-020803`
- `TC-020804`
- `TC-020805`
- `TC-020807`
- `TC-020808`
- `TC-020809`
- `TC-020810`
- `TC-020811`
- `TC-020812`
- `TC-020813`
- `TC-020814`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
