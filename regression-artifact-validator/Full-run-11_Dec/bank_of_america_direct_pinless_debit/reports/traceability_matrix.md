# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-d213673ab2` · Filter `full-atl105` · Selection `{"network": ["BANK_OF_AMERICA_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:25:51.970265+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:25:53.806512+00:00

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
| BR-EF3DD961 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014666 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014667 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014668 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014669 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014670 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014671 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014672 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014673 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014674 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014675 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014676 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014677 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014678 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014679 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014680 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014681 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014682 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014683 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014684 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014685 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014686 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014687 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014688 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014689 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014690 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014691 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014692 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014693 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014704 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014628 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014629 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014630 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014631 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014632 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014633 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014634 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014635 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014636 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014637 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014638 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014639 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014640 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014641 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014642 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014643 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014644 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014645 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014646 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014647 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014648 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014649 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014650 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014651 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014652 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014653 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014654 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014656 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014657 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014658 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014659 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014660 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014661 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014662 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014663 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014664 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014665 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014702 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014703 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014698 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014699 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014700 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014694 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014695 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014697 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014701 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-EF3DD961 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Bank of America Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014666** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014666 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014667** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014667 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014668** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014668 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014669** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014669 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014670** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014670 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014671** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014671 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014672** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014672 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014673** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014673 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014674** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014674 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014675** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014675 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014676** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014676 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014677** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014677 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014678** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014678 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014679** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014679 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014680** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014680 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014681** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014681 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014682** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014682 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014683** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014683 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014684** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014684 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014685** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014685 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014686** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014686 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014687** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014687 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014688** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014688 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014689** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014689 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014690** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014690 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014691** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014691 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014692** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014692 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014693** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014693 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014704** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014704 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014628** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014628 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014629** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014629 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014630** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014630 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014631** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014631 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014632** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014632 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014633** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014633 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014634** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014634 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014635** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014635 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014636** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014636 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014637** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014637 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014638** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014638 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014639** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014639 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014640** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014640 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014641** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014641 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014642** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014642 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014643** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014643 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014644** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014644 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014645** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014645 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014646** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014646 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014647** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014647 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014648** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014648 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014649** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014649 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014650** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014650 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014651** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014651 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014652** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014652 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014653** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014653 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014654** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014654 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014656** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014656 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014657** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014657 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014658** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014658 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014659** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014659 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014660** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014660 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014661** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014661 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014662** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014662 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014663** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014663 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014664** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014664 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014665** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014665 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014702** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014702 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014703** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014703 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014698** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014698 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014699** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014699 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014700** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014700 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014694** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014694 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014695** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014695 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014697** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014697 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-014701** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014701 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-014628`
- `TC-014629`
- `TC-014630`
- `TC-014631`
- `TC-014632`
- `TC-014633`
- `TC-014634`
- `TC-014635`
- `TC-014636`
- `TC-014637`
- `TC-014638`
- `TC-014639`
- `TC-014640`
- `TC-014641`
- `TC-014642`
- `TC-014643`
- `TC-014644`
- `TC-014645`
- `TC-014646`
- `TC-014647`
- `TC-014648`
- `TC-014649`
- `TC-014650`
- `TC-014651`
- `TC-014652`
- `TC-014653`
- `TC-014654`
- `TC-014656`
- `TC-014657`
- `TC-014658`
- `TC-014659`
- `TC-014660`
- `TC-014661`
- `TC-014662`
- `TC-014663`
- `TC-014664`
- `TC-014665`
- `TC-014666`
- `TC-014667`
- `TC-014668`
- `TC-014669`
- `TC-014670`
- `TC-014671`
- `TC-014672`
- `TC-014673`
- `TC-014674`
- `TC-014675`
- `TC-014676`
- `TC-014677`
- `TC-014678`
- `TC-014679`
- `TC-014680`
- `TC-014681`
- `TC-014682`
- `TC-014683`
- `TC-014684`
- `TC-014685`
- `TC-014686`
- `TC-014687`
- `TC-014688`
- `TC-014689`
- `TC-014690`
- `TC-014691`
- `TC-014692`
- `TC-014693`
- `TC-014694`
- `TC-014695`
- `TC-014697`
- `TC-014698`
- `TC-014699`
- `TC-014700`
- `TC-014701`
- `TC-014702`
- `TC-014703`
- `TC-014704`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
