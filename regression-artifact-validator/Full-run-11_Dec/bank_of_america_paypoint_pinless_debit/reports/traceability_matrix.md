# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-218967d4da` · Filter `full-atl105` · Selection `{"network": ["BANK_OF_AMERICA_PAYPOINT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:20:30.711989+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:20:31.968591+00:00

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
| BR-770DD73D | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014076 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014077 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014078 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014079 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014080 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014081 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014082 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014083 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014084 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014085 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014086 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014087 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014088 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014089 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014090 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014091 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014092 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014093 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014094 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014095 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014096 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014097 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014098 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014099 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014100 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014101 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014102 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014103 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014114 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014038 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014039 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014040 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014041 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014042 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014043 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014044 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014045 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014046 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014047 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014048 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014049 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014050 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014051 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014052 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014053 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014054 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014055 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014056 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014057 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014058 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014059 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014060 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014061 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014062 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014063 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014064 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014066 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014067 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014068 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014069 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014070 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014071 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014072 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014073 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014074 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014075 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014112 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014113 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014108 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014109 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014110 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014104 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014105 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014107 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014111 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-770DD73D — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Bank of America PayPoint PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014076** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014076 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014077** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014077 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014078** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014078 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014079** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014079 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014080** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014080 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014081** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014081 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014082** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014082 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014083** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014083 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014084** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014084 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014085** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014085 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014086** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014086 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014087** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014087 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014088** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014088 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014089** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014089 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014090** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014090 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014091** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014091 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014092** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014092 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014093** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014093 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014094** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014094 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014095** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014095 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014096** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014096 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014097** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014097 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014098** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014098 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014099** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014099 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014100** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014100 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014101** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014101 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014102** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014102 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014103** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014103 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014114** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014114 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014038** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014038 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014039** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014039 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014040** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014040 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014041** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014041 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014042** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014042 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014043** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014043 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014044** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014044 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014045** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014045 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014046** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014046 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014047** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014047 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014048** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014048 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014049** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014049 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014050** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014050 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014051 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014052** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014052 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014053** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014053 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014054** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014054 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014055** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014055 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014056** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014056 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014057** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014057 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014058** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014058 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014059** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014059 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014060** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014060 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014061** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014061 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014062** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014062 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014063** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014063 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014064** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014064 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014066** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014066 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014067** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014067 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014068** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014068 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014069** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014069 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014070** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014070 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014071** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014071 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014072** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014072 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014073** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014073 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014074** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014074 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014075** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014075 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014112** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014112 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014113** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014113 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014108** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014108 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014109** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014109 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014110** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014110 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014104** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014104 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014105** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014105 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014107** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014107 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-014111** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014111 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-014038`
- `TC-014039`
- `TC-014040`
- `TC-014041`
- `TC-014042`
- `TC-014043`
- `TC-014044`
- `TC-014045`
- `TC-014046`
- `TC-014047`
- `TC-014048`
- `TC-014049`
- `TC-014050`
- `TC-014051`
- `TC-014052`
- `TC-014053`
- `TC-014054`
- `TC-014055`
- `TC-014056`
- `TC-014057`
- `TC-014058`
- `TC-014059`
- `TC-014060`
- `TC-014061`
- `TC-014062`
- `TC-014063`
- `TC-014064`
- `TC-014066`
- `TC-014067`
- `TC-014068`
- `TC-014069`
- `TC-014070`
- `TC-014071`
- `TC-014072`
- `TC-014073`
- `TC-014074`
- `TC-014075`
- `TC-014076`
- `TC-014077`
- `TC-014078`
- `TC-014079`
- `TC-014080`
- `TC-014081`
- `TC-014082`
- `TC-014083`
- `TC-014084`
- `TC-014085`
- `TC-014086`
- `TC-014087`
- `TC-014088`
- `TC-014089`
- `TC-014090`
- `TC-014091`
- `TC-014092`
- `TC-014093`
- `TC-014094`
- `TC-014095`
- `TC-014096`
- `TC-014097`
- `TC-014098`
- `TC-014099`
- `TC-014100`
- `TC-014101`
- `TC-014102`
- `TC-014103`
- `TC-014104`
- `TC-014105`
- `TC-014107`
- `TC-014108`
- `TC-014109`
- `TC-014110`
- `TC-014111`
- `TC-014112`
- `TC-014113`
- `TC-014114`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
