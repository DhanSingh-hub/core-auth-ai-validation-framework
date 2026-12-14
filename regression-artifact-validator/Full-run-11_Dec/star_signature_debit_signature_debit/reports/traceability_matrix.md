# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-f07621c0c5` · Filter `full-atl105` · Selection `{"network": ["STAR_SIGNATURE_DEBIT"], "platform": ["BUYPASS"], "program": ["SIGNATURE_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:28:20.740421+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:28:22.016743+00:00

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
| Total scenarios / test cases | 105 / 334 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-11A9A258 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 513 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023693 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023694 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023695 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023696 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023697 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023698 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023699 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023700 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023701 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023702 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023703 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023704 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023705 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023706 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023735 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023736 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023737 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023738 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023739 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023740 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023741 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023742 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023743 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023744 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023745 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023746 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023747 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023748 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023645 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023646 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023647 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023648 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023649 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023650 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023651 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023652 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023653 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023654 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023655 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023656 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023657 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023658 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023659 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023660 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023752 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023754 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023662 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023663 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023664 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023665 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023666 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023667 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023668 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023669 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023670 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023671 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023672 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023673 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023674 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023675 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023676 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023677 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-023749 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023721 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023722 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023723 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023724 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023725 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023726 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023727 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023728 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023729 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023730 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023731 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023732 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023733 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-023734 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023679 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023680 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023681 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023682 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023683 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023684 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023685 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023686 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023687 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023688 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023689 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023690 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023691 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023707 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023708 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023709 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023710 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023711 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023712 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023713 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023714 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023715 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023716 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023717 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023718 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023719 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-023720 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023519 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023520 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023521 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023522 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023523 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023524 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023525 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023526 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023527 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023528 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023529 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023530 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023531 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023532 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023533 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023534 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023535 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023536 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023537 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023538 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023539 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023540 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023541 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023542 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023543 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023544 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023545 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023546 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023547 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023548 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023549 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023613 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023614 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023615 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023616 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023617 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023618 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023619 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023620 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023621 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023622 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023623 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023624 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023625 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023626 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023627 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023628 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023629 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023630 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023631 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023632 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023633 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023634 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023635 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023636 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023637 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023638 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023639 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023640 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023641 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023642 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023643 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023644 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023415 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023416 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023417 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023418 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023419 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023420 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023421 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023422 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023423 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023424 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023425 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023426 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023427 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023428 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023429 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023430 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023431 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023432 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023433 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023434 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023435 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023436 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023437 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023438 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023439 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023440 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023441 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023442 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023443 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023445 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023446 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023447 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023750 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023753 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023448 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023449 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023450 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023451 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023452 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023453 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023454 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023455 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023456 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023457 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023458 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023459 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023460 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023461 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023462 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023463 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023464 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023465 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023466 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023467 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023468 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023469 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023470 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023471 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023472 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023473 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023474 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023475 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023477 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023478 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023479 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023751 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023582 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023583 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023584 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023585 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023586 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023587 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023588 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023589 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023590 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023591 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023592 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023593 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023594 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023595 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023596 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023597 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023598 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023599 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023600 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023601 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023602 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023603 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023604 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023605 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023606 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023607 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023608 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023609 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023610 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023611 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023612 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023480 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023481 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023482 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023483 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023484 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023485 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023486 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023487 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023488 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023489 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023490 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023491 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023492 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023493 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023494 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023495 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023496 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023497 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023498 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023499 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023500 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023501 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023502 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023503 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023504 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023505 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023506 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023507 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023508 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023509 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023511 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023512 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023513 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023514 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023515 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023516 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023517 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023518 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023550 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023551 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023552 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023553 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023554 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023555 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023556 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023557 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023558 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023559 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023560 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023561 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023562 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023563 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023564 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023565 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023566 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023567 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023568 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023569 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023570 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023571 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023572 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023573 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023574 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023575 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023576 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023577 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023578 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023579 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023580 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-023581 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-11A9A258 | BUYPASS ATL105 STAR Signature Debit Signature Debit | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-11A9A258 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 STAR Signature Debit Signature Debit
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023693** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023693 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023694** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023694 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023695** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023695 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023696** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023696 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023697** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023697 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023698** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023698 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023699** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023699 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023700** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023700 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023701** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023701 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023702** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023702 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023703** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023703 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023704** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023704 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023705** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023705 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023706** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe — TC-023706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023706 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023735** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023735 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023736** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023736 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023737** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023737 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023738** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023738 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023739** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023739 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023740** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023740 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023741** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023741 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023742** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023742 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023743** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023743 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023744** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023744 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023745** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023745 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023746** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023746 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023747** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023747 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023748** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device — TC-023748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023748 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023645** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023645 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023646** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023646 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023647** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023647 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023648** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023648 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023649** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023649 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023650** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023650 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023651** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023651 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023652** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023652 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023653** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023653 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023654** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023654 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023655** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023655 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023656** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023656 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023657** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023657 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023658** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023658 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023659** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023659 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023660** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023660 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023752** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023754** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip — TC-023754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023754 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023662** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023662 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023663** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023663 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023664** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023664 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023665** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023665 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023666** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023666 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023667** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023667 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023668** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023668 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023669** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023669 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023670** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023670 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023671** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023671 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023672** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023672 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023673** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023673 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023674** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023674 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023675** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023675 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023676** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023676 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023677** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023677 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023749** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip — TC-023749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023749 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023721** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023721 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023722** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023722 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023723** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023723 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023724** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023724 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023725** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023725 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023726** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023726 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023727** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023727 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023728** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023728 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023729** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023729 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023730** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023730 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023731** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023731 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023732** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023732 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023733** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023733 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023734** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback — TC-023734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023734 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023679** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023679 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023680** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023680 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023681** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023681 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023682** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023682 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023683** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023683 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023684** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023684 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023685** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023685 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023686** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023686 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023687** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023687 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023688** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023688 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023689** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023689 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023690** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023690 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023691** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe — TC-023691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023691 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023707** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023707 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023708** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023708 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023709** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023709 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-023710** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023710 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023711** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023711 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-023712** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023712 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023713** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023713 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023714** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023714 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023715** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023715 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-023716** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023716 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023717** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023717 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023718** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023718 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023719** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023719 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-023720** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed — TC-023720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023720 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023519** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023519 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023520** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023520 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023521** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023521 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023522** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023522 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023523** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023523 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023524** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023524 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023525** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023525 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023526** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023526 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023527** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023527 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023528** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023528 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023529** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023529 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023530** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023530 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023531** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023531 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023532** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023532 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023533** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023533 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023534** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023534 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023535** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023535 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023536** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023536 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023537** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023537 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023538** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023538 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023539** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023539 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023540** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023540 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023541** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023541 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023542** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023542 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023543** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023543 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023544** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023544 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023545** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023545 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023546** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023546 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023547** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023547 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023548** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023548 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023549** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe — TC-023549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023549 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023613** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023613 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023614** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023614 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023615** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023615 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023616** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023616 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023617** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023617 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023618** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023618 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023619** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023619 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023620** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023620 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023621** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023621 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023622** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023622 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023623** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023623 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023624** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023624 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023625** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023625 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023626** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023626 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023627** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023627 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023628** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023628 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023629** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023629 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023630** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023630 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023631** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023631 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023632** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023632 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023633** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023633 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023634** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023634 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023635** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023635 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023636** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023636 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023637** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023637 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023638** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023638 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023639** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023639 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023640** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023640 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023641** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023641 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023642** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023642 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023643** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023643 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023644** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-023644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023644 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023415** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023415 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023416** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023416 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023417** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023417 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023418** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023418 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023419** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023419 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023420** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023420 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023421** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023421 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023422** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023422 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023423** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023423 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023424** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023424 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023425** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023425 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023426** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023426 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023427** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023427 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023428** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023428 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023429** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023429 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023430** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023430 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023431** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023431 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023432** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023432 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023433** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023433 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023434** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023434 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023435** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023435 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023436** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023436 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023437** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023437 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023438** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023438 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023439** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023439 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023440** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023440 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023441** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023441 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023442** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023442 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023443** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023443 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023445** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023445 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023446** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023446 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023447** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023447 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023750** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023750 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023753** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip — TC-023753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023448** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023448 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023449** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023449 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023450** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023450 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023451** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023451 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023452** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023452 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023453** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023453 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023454** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023454 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023455** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023455 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023456** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023456 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023457** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023457 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023458** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023458 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023459** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023459 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023460** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023460 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023461** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023461 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023462** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023462 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023463** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023463 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023464** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023464 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023465** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023465 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023466** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023466 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023467** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023467 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023468** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023468 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023469** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023469 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023470** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023470 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023471** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023471 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023472** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023472 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023473** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023473 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023474** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023474 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023475** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023475 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023477** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023477 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023478** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023478 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023479** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023479 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023751** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip — TC-023751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023751 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023582** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023582 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023583** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023583 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023584** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023584 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023585** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023585 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023586** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023586 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023587** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023587 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023588** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023588 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023589** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023589 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023590** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023590 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023591** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023592** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023592 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023593** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023593 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023594** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023594 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023595** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023595 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023596** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023596 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023597** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023597 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023598** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023598 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023599** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023599 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023600** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023600 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023601** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023601 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023602** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023602 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023603** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023603 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023604** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023604 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023605** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023605 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023606** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023606 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023607** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023607 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023608** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023608 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023609** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023609 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023610** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023610 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023611** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023611 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023612** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback — TC-023612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023612 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023480** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023480 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023481** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023481 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023482** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023482 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023483** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023483 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023484** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023484 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023485** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023485 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023486** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023486 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023487** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023487 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023488** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023488 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023489** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023489 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023490** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023490 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023491** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023491 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023492** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023492 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023493** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023493 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023494** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023494 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023495** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023495 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023496** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023496 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023497** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023497 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023498** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023498 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023499** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023499 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023500** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023500 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023501** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023501 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023502** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023502 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023503** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023503 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023504** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023504 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023505** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023505 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023506** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023506 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023507** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023507 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023508** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023508 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023509** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023509 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023511** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023511 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023512** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023512 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023513** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023513 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023514** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023514 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023515** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023515 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023516** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023516 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023517** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023517 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023518** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe — TC-023518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023518 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023550** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023550 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023551** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023551 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023552** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023552 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023553** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023553 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023554** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023554 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023555** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023555 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023556** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023556 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023557** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023557 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023558** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023558 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023559** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023559 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023560** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023560 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023561** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023561 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023562** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023562 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023563** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023563 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023564** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023564 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023565** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023565 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-023566** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023566 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023567** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023567 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-023568** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023568 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023569** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023569 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-023570** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023570 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-023571** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023571 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023572** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023572 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-023573** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023573 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023574** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023574 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-023575** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023575 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-023576** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023576 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023577** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023577 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023578** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023578 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023579** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023579 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023580** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023580 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-023581** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed — TC-023581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-023581 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-023415`
- `TC-023416`
- `TC-023417`
- `TC-023418`
- `TC-023419`
- `TC-023420`
- `TC-023421`
- `TC-023422`
- `TC-023423`
- `TC-023424`
- `TC-023425`
- `TC-023426`
- `TC-023427`
- `TC-023428`
- `TC-023429`
- `TC-023430`
- `TC-023431`
- `TC-023432`
- `TC-023433`
- `TC-023434`
- `TC-023435`
- `TC-023436`
- `TC-023437`
- `TC-023438`
- `TC-023439`
- `TC-023440`
- `TC-023441`
- `TC-023442`
- `TC-023443`
- `TC-023445`
- `TC-023446`
- `TC-023447`
- `TC-023448`
- `TC-023449`
- `TC-023450`
- `TC-023451`
- `TC-023452`
- `TC-023453`
- `TC-023454`
- `TC-023455`
- `TC-023456`
- `TC-023457`
- `TC-023458`
- `TC-023459`
- `TC-023460`
- `TC-023461`
- `TC-023462`
- `TC-023463`
- `TC-023464`
- `TC-023465`
- `TC-023466`
- `TC-023467`
- `TC-023468`
- `TC-023469`
- `TC-023470`
- `TC-023471`
- `TC-023472`
- `TC-023473`
- `TC-023474`
- `TC-023475`
- `TC-023477`
- `TC-023478`
- `TC-023479`
- `TC-023480`
- `TC-023481`
- `TC-023482`
- `TC-023483`
- `TC-023484`
- `TC-023485`
- `TC-023486`
- `TC-023487`
- `TC-023488`
- `TC-023489`
- `TC-023490`
- `TC-023491`
- `TC-023492`
- `TC-023493`
- `TC-023494`
- `TC-023495`
- `TC-023496`
- `TC-023497`
- `TC-023498`
- `TC-023499`
- `TC-023500`
- `TC-023501`
- `TC-023502`
- `TC-023503`
- `TC-023504`
- `TC-023505`
- `TC-023506`
- `TC-023507`
- `TC-023508`
- `TC-023509`
- `TC-023511`
- `TC-023512`
- `TC-023513`
- `TC-023514`
- `TC-023515`
- `TC-023516`
- `TC-023517`
- `TC-023518`
- `TC-023519`
- `TC-023520`
- `TC-023521`
- `TC-023522`
- `TC-023523`
- `TC-023524`
- `TC-023525`
- `TC-023526`
- `TC-023527`
- `TC-023528`
- `TC-023529`
- `TC-023530`
- `TC-023531`
- `TC-023532`
- `TC-023533`
- `TC-023534`
- `TC-023535`
- `TC-023536`
- `TC-023537`
- `TC-023538`
- `TC-023539`
- `TC-023540`
- `TC-023541`
- `TC-023542`
- `TC-023543`
- `TC-023544`
- `TC-023545`
- `TC-023546`
- `TC-023547`
- `TC-023548`
- `TC-023549`
- `TC-023550`
- `TC-023551`
- `TC-023552`
- `TC-023553`
- `TC-023554`
- `TC-023555`
- `TC-023556`
- `TC-023557`
- `TC-023558`
- `TC-023559`
- `TC-023560`
- `TC-023561`
- `TC-023562`
- `TC-023563`
- `TC-023564`
- `TC-023565`
- `TC-023566`
- `TC-023567`
- `TC-023568`
- `TC-023569`
- `TC-023570`
- `TC-023571`
- `TC-023572`
- `TC-023573`
- `TC-023574`
- `TC-023575`
- `TC-023576`
- `TC-023577`
- `TC-023578`
- `TC-023579`
- `TC-023580`
- `TC-023581`
- `TC-023582`
- `TC-023583`
- `TC-023584`
- `TC-023585`
- `TC-023586`
- `TC-023587`
- `TC-023588`
- `TC-023589`
- `TC-023590`
- `TC-023591`
- `TC-023592`
- `TC-023593`
- `TC-023594`
- `TC-023595`
- `TC-023596`
- `TC-023597`
- `TC-023598`
- `TC-023599`
- `TC-023600`
- `TC-023601`
- `TC-023602`
- `TC-023603`
- `TC-023604`
- `TC-023605`
- `TC-023606`
- `TC-023607`
- `TC-023608`
- `TC-023609`
- `TC-023610`
- `TC-023611`
- `TC-023612`
- `TC-023613`
- `TC-023614`
- `TC-023615`
- `TC-023616`
- `TC-023617`
- `TC-023618`
- `TC-023619`
- `TC-023620`
- `TC-023621`
- `TC-023622`
- `TC-023623`
- `TC-023624`
- `TC-023625`
- `TC-023626`
- `TC-023627`
- `TC-023628`
- `TC-023629`
- `TC-023630`
- `TC-023631`
- `TC-023632`
- `TC-023633`
- `TC-023634`
- `TC-023635`
- `TC-023636`
- `TC-023637`
- `TC-023638`
- `TC-023639`
- `TC-023640`
- `TC-023641`
- `TC-023642`
- `TC-023643`
- `TC-023644`
- `TC-023645`
- `TC-023646`
- `TC-023647`
- `TC-023648`
- `TC-023649`
- `TC-023650`
- `TC-023651`
- `TC-023652`
- `TC-023653`
- `TC-023654`
- `TC-023655`
- `TC-023656`
- `TC-023657`
- `TC-023658`
- `TC-023659`
- `TC-023660`
- `TC-023662`
- `TC-023663`
- `TC-023664`
- `TC-023665`
- `TC-023666`
- `TC-023667`
- `TC-023668`
- `TC-023669`
- `TC-023670`
- `TC-023671`
- `TC-023672`
- `TC-023673`
- `TC-023674`
- `TC-023675`
- `TC-023676`
- `TC-023677`
- `TC-023679`
- `TC-023680`
- `TC-023681`
- `TC-023682`
- `TC-023683`
- `TC-023684`
- `TC-023685`
- `TC-023686`
- `TC-023687`
- `TC-023688`
- `TC-023689`
- `TC-023690`
- `TC-023691`
- `TC-023693`
- `TC-023694`
- `TC-023695`
- `TC-023696`
- `TC-023697`
- `TC-023698`
- `TC-023699`
- `TC-023700`
- `TC-023701`
- `TC-023702`
- `TC-023703`
- `TC-023704`
- `TC-023705`
- `TC-023706`
- `TC-023707`
- `TC-023708`
- `TC-023709`
- `TC-023710`
- `TC-023711`
- `TC-023712`
- `TC-023713`
- `TC-023714`
- `TC-023715`
- `TC-023716`
- `TC-023717`
- `TC-023718`
- `TC-023719`
- `TC-023720`
- `TC-023721`
- `TC-023722`
- `TC-023723`
- `TC-023724`
- `TC-023725`
- `TC-023726`
- `TC-023727`
- `TC-023728`
- `TC-023729`
- `TC-023730`
- `TC-023731`
- `TC-023732`
- `TC-023733`
- `TC-023734`
- `TC-023735`
- `TC-023736`
- `TC-023737`
- `TC-023738`
- `TC-023739`
- `TC-023740`
- `TC-023741`
- `TC-023742`
- `TC-023743`
- `TC-023744`
- `TC-023745`
- `TC-023746`
- `TC-023747`
- `TC-023748`
- `TC-023749`
- `TC-023750`
- `TC-023751`
- `TC-023752`
- `TC-023753`
- `TC-023754`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
