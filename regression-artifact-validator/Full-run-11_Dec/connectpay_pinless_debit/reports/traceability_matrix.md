# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-020ef920e8` · Filter `full-atl105` · Selection `{"network": ["CONNECTPAY"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:14:06.753156+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:14:07.952904+00:00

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
| BR-E3E60A1E | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014961 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014962 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014963 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014964 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014965 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014966 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014967 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014968 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014969 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014970 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014971 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014972 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014973 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014974 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014975 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014976 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014977 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014978 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014979 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014980 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014981 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014982 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014983 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014984 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014985 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014986 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014987 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014988 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014999 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014923 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014924 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014925 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014926 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014927 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014928 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014929 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014930 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014931 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014932 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014933 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014934 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014935 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014936 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014937 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014938 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014939 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014940 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014941 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014942 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014943 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014944 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014945 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014946 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014947 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014948 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014949 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014951 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014952 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014953 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014954 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014955 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014956 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014957 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014958 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014959 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014960 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014997 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014998 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014993 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014994 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014995 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014989 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014990 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014992 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014996 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-E3E60A1E — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 ConnectPay PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014961** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014961 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014962** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014962 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014963** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014963 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014964** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014964 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014965** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014965 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014966** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014966 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014967** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014967 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014968** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014968 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014969** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014969 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014970** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014970 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014971** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014971 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014972** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014972 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014973** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014973 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014974** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014974 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014975** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014975 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014976** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014976 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014977** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014977 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014978** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014978 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014979** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014979 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014980** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014980 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014981** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014981 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014982** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014982 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014983** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014983 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014984** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014984 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014985** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014985 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014986** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014986 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014987** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014987 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014988** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014988 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014999** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014999 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014923** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014923 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014924** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014924 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014925** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014925 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014926** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014926 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014927** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014927 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014928** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014928 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014929** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014929 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014930** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014930 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014931** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014931 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014932** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014932 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014933** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014933 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014934** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014934 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014935** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014935 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014936** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014936 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014937** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014937 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014938** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014938 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014939** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014939 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014940** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014940 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014941** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014941 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014942** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014942 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014943** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014943 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014944** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014944 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014945** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014945 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014946** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014946 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014947** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014947 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014948** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014948 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014949** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014949 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014951** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014951 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014952** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014952 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014953** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014953 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014954** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014954 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014955** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014955 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014956** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014956 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014957** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014957 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014958** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014958 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014959** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014959 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014960** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014960 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014997** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014997 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014998** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014998 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014993** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014993 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014994** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014994 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014995** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014995 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014989** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014989 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014990** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014990 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014992** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014992 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-014996** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014996 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-014923`
- `TC-014924`
- `TC-014925`
- `TC-014926`
- `TC-014927`
- `TC-014928`
- `TC-014929`
- `TC-014930`
- `TC-014931`
- `TC-014932`
- `TC-014933`
- `TC-014934`
- `TC-014935`
- `TC-014936`
- `TC-014937`
- `TC-014938`
- `TC-014939`
- `TC-014940`
- `TC-014941`
- `TC-014942`
- `TC-014943`
- `TC-014944`
- `TC-014945`
- `TC-014946`
- `TC-014947`
- `TC-014948`
- `TC-014949`
- `TC-014951`
- `TC-014952`
- `TC-014953`
- `TC-014954`
- `TC-014955`
- `TC-014956`
- `TC-014957`
- `TC-014958`
- `TC-014959`
- `TC-014960`
- `TC-014961`
- `TC-014962`
- `TC-014963`
- `TC-014964`
- `TC-014965`
- `TC-014966`
- `TC-014967`
- `TC-014968`
- `TC-014969`
- `TC-014970`
- `TC-014971`
- `TC-014972`
- `TC-014973`
- `TC-014974`
- `TC-014975`
- `TC-014976`
- `TC-014977`
- `TC-014978`
- `TC-014979`
- `TC-014980`
- `TC-014981`
- `TC-014982`
- `TC-014983`
- `TC-014984`
- `TC-014985`
- `TC-014986`
- `TC-014987`
- `TC-014988`
- `TC-014989`
- `TC-014990`
- `TC-014992`
- `TC-014993`
- `TC-014994`
- `TC-014995`
- `TC-014996`
- `TC-014997`
- `TC-014998`
- `TC-014999`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
