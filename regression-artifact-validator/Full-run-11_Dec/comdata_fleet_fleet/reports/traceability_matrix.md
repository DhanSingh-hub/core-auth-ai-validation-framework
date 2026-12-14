# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-9ce2e598bf` · Filter `full-atl105` · Selection `{"network": ["COMDATA_FLEET"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:57:27.552635+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:57:33.684225+00:00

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
| Total scenarios / test cases | 108 / 243 |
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
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010937 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010938 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010939 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010940 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010945 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010946 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010947 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010948 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010933 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010934 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010935 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010936 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010941 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010942 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010943 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010944 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010950 |  | PASS | test_data/TD-TC-010950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010863 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010864 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010865 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010866 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010867 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010868 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010869 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010870 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010871 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010872 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010873 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010874 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010875 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010876 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010877 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-010952 |  | PASS | test_data/TD-TC-010952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010894 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010895 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010896 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010897 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010898 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010899 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010900 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010901 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010902 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010903 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010904 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010905 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010906 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010907 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010908 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010847 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010848 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010849 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010850 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010851 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010852 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010853 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010854 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010855 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010856 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010857 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010858 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010859 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010860 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010861 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010878 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010879 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010880 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010881 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010882 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010883 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010884 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010885 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010886 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010887 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010888 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010889 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010890 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010891 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010892 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-010893 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010746 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010747 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010748 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010749 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010750 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010751 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010752 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010753 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010754 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010755 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010756 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010757 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010758 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010759 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010760 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010761 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010762 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010763 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010764 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010765 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010766 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010767 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010768 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010769 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010770 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010771 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010772 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010773 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010774 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010775 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010776 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010777 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010778 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010814 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010815 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010816 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010817 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010818 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010819 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010820 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010821 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010822 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010823 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010824 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010825 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010826 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010827 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010828 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010829 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010830 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010831 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010832 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010833 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010834 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010835 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010836 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010837 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010838 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010839 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010840 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010841 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010842 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010843 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010844 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010845 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010846 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010706 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010707 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010708 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010709 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010710 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010711 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010712 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010713 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010714 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010715 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010716 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010717 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010718 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010719 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010720 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010721 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010722 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010723 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010724 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010725 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010726 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010727 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010728 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010729 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010730 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010731 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010732 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010733 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010734 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010735 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010736 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010737 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010738 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010740 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010741 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010742 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010743 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010744 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010745 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010779 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010780 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010781 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010782 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010783 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010784 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010785 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010786 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010787 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010788 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010789 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010790 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010791 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010792 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010793 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010794 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010795 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010796 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010797 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010798 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010799 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010800 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010801 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010802 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010803 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010804 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010805 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010806 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010807 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010808 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010809 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010810 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010811 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010812 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-010813 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010915 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010916 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010917 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010918 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010919 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010920 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010927 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010928 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010929 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010930 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010931 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010932 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request | TC-010951 |  | PASS | test_data/TD-TC-010951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-010909 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-010910 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-010911 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-010912 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-010913 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL | business_scenario | request | TC-010921 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL | business_scenario | request | TC-010922 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL | business_scenario | request | TC-010923 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL | business_scenario | request | TC-010924 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL | business_scenario | request | TC-010925 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL | business_scenario | request | TC-010926 |  | REJECTED_FINAL |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-232A8274 | BUYPASS ATL105 COMDATA Fleet Fleet | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-232A8274 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 COMDATA Fleet Fleet
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010937** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe — TC-010937 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010937 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010938** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe — TC-010938 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010938 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010939** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe — TC-010939 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010939 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (account_verification, Account Verification): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010940** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe — TC-010940 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010940 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010945** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device — TC-010945 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010945 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010946** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device — TC-010946 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010946 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010947** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device — TC-010947 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010947 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (account_verification, Account Verification): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010948** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device — TC-010948 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010948 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010933** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe — TC-010933 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010933 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010934** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe — TC-010934 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010934 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010935** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe — TC-010935 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010935 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (account_verification, Account Verification): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010936** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe — TC-010936 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010936 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010941** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed — TC-010941 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010941 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010942** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed — TC-010942 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010942 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010943** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed — TC-010943 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010943 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (account_verification, Account Verification): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010944** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed — TC-010944 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010944 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010950** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed — TC-010950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010950.json` — 4 segments, 32 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 077` (spec_derived, pNone)
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010863** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010863 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010863 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010864** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010864 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010864 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010865** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010865 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010865 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010866** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010866 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010866 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-010867** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010867 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010867 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010868** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010868 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010868 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-010869** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010869 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010869 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010870** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010870 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010870 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010871** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010871 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010871 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010872** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010872 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010872 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-010873** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010873 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010873 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010874** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010874 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010874 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010875** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010875 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010875 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010876** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010876 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010876 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010877** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010877 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010877 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010952** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-010952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010952.json` — 5 segments, 34 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010894** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010894 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010894 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010895** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010895 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010895 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010896** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010896 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010896 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010897** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010897 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010897 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-010898** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010898 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010898 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010899** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010899 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010899 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-010900** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010900 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010900 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010901** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010901 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010901 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010902** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010902 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010902 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010903** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010903 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010903 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-010904** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010904 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010904 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010905** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010905 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010905 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010906** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010906 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010906 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010907** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010907 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010907 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010908** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010908 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010908 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010847** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010847 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010847 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010848** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010848 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010848 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010849** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010849 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010849 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010850** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010850 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010850 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-010851** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010851 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010851 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010852** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010852 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010852 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-010853** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010853 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010853 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010854** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010854 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010854 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010855** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010855 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010855 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010856** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010856 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010856 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-010857** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010857 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010857 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010858** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010858 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010858 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010859** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010859 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010859 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010860** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010860 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010860 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010861** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe — TC-010861 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010861 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010878** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010878 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010878 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010879** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010879 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010879 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010880** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010880 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010880 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010881** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010881 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010881 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
  - **TC-010882** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010882 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010882 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010883** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010883 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010883 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (reversal, Purchase Reversal): `no file`
  - **TC-010884** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010884 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010884 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010885** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010885 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010885 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010886** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010886 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010886 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010887** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010887 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010887 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (cancellation, Cancellation): `no file`
  - **TC-010888** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010888 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010888 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (cancellation, Cancellation): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010889** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010889 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010889 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010890** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010890 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010890 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010891** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010891 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010891 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010892** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010892 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010892 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (auth_only, Authorization Only): `no file`
    - Step 2 (completion, Purchase/Capture): `no file`
  - **TC-010893** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed — TC-010893 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010893 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010746** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010746 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010746 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010747** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010747 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010747 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010748** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010748 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010748 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010749** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010749 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010749 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010750** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010750 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010750 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010751** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010751 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010751 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010752** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010752 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010752 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010753** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010753 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010753 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010754** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010754 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010754 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010755** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010755 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010755 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010756** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010756 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010756 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010757** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010757 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010757 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010758** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010758 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010758 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010759** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010759 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010759 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010760** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010760 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010760 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010761** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010761 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010762** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010762 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010762 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010763** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010763 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010763 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010764** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010764 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010764 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-010765** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010765 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010765 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010766** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010766 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010766 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-010767** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010767 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010767 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-010768** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010768 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010768 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010769** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010769 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010769 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010770** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010770 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010770 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010771** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010771 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010771 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010772** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010772 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010772 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010773** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010773 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010773 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010774** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010774 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010774 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010775** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010775 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010775 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010776** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010776 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010776 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010777** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010777 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010777 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010778** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010778 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010778 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010814** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010814 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010814 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010815** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010815 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010815 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010816** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010816 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010816 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010817** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010817 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010817 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010818** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010818 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010818 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010819** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010819 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010819 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010820** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010820 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010820 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010821** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010821 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010821 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010822** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010822 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010822 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010823** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010823 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010823 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010824** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010824 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010824 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010825** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010825 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010825 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010826** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010826 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010826 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010827** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010827 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010827 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010828** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010828 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010828 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010829** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010829 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010829 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010830** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010830 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010830 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010831** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010831 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010831 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010832** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010832 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010832 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-010833** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010833 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010833 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010834** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010834 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010834 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-010835** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010835 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010835 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-010836** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010836 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010836 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010837** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010837 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010837 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010838** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010838 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010838 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010839** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010839 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010839 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010840** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010840 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010840 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010841** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010841 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010841 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010842** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010842 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010842 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010843** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010843 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010843 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010844** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010844 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010844 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010845** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010845 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010845 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010846** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010846 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010846 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010706** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010706 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010706 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010707** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010707 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010707 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010708** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010708 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010708 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010709** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010709 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010709 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010710** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010710 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010710 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010711** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010711 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010711 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010712** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010712 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010712 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010713** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010713 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010713 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010714** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010714 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010714 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010715** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010715 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010715 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010716** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010716 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010716 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010717** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010717 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010717 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010718** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010718 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010718 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010719** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010719 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010719 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010720** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010720 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010720 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010721** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010721 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010721 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010722** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010722 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010722 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010723** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010723 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010723 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010724** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010724 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010724 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010725** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010725 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010725 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010726** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010726 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010726 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010727** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010727 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010727 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010728** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010728 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010728 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-010729** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010729 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010729 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010730** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010730 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010730 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-010731** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010731 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010731 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-010732** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010732 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010732 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010733** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010733 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010733 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010734** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010734 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010734 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010735** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010735 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010735 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010736** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010736 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010736 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010737** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010737 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010737 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010738** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010738 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010738 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010740** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010740 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010740 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010741** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010741 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010741 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010742** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010742 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010742 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010743** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010743 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010743 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010744** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010744 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010744 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010745** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-010745 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010745 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010779** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010779 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010779 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010780** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010780 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010780 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010781** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010781 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010781 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010782** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010782 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010782 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010783** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010783 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010783 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010784** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010784 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010784 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010785** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010785 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010785 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010786** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010786 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010786 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010787** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010787 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010787 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010788** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010788 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010788 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010789** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010789 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010789 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010790** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010790 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010790 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010791** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010791 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010791 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010792** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010792 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010792 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010793** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010793 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010793 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010794** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010794 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010794 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010795** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010795 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010795 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010796** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010796 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010796 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010797** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010797 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010797 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010798** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010798 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010798 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010799** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010799 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010799 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (void, Purchase Reversal): `no file`
  - **TC-010800** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010800 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010800 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010801** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010801 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010801 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-010802** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010802 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010802 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-010803** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010803 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010803 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010804** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010804 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010804 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-010805** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010805 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010805 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010806** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010806 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010806 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-010807** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010807 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010807 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010808** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010808 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010808 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010809** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010809 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010809 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010810** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010810 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010810 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010811** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010811 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010811 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010812** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010812 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010812 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010813** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed — TC-010813 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010813 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010915** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010915 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010915 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010916** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010916 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010916 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010917** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010917 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010917 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010918** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010918 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010918 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010919** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010919 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010919 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010920** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010920 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010920 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010927** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010927 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010927 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010928** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010928 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010928 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010929** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010929 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010929 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010930** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010930 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010930 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010931** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010931 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010931 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010932** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010932 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010932 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010951** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010951.json` — 4 segments, 33 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010909** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe — TC-010909 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010909 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010910** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe — TC-010910 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010910 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010911** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe — TC-010911 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010911 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010912** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe — TC-010912 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010912 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010913** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe — TC-010913 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010913 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010921** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed — TC-010921 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010921 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010922** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed — TC-010922 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010922 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010923** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed — TC-010923 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010923 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010924** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed — TC-010924 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010924 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (reversal, Purchase Reversal): `no file`
  - **TC-010925** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed — TC-010925 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010925 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-010926** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed — TC-010926 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: _Expected test data file for TC-010926 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-010706`
- `TC-010707`
- `TC-010708`
- `TC-010709`
- `TC-010710`
- `TC-010711`
- `TC-010712`
- `TC-010713`
- `TC-010714`
- `TC-010715`
- `TC-010716`
- `TC-010717`
- `TC-010718`
- `TC-010719`
- `TC-010720`
- `TC-010721`
- `TC-010722`
- `TC-010723`
- `TC-010724`
- `TC-010725`
- `TC-010726`
- `TC-010727`
- `TC-010728`
- `TC-010729`
- `TC-010730`
- `TC-010731`
- `TC-010732`
- `TC-010733`
- `TC-010734`
- `TC-010735`
- `TC-010736`
- `TC-010737`
- `TC-010738`
- `TC-010740`
- `TC-010741`
- `TC-010742`
- `TC-010743`
- `TC-010744`
- `TC-010745`
- `TC-010746`
- `TC-010747`
- `TC-010748`
- `TC-010749`
- `TC-010750`
- `TC-010751`
- `TC-010752`
- `TC-010753`
- `TC-010754`
- `TC-010755`
- `TC-010756`
- `TC-010757`
- `TC-010758`
- `TC-010759`
- `TC-010760`
- `TC-010761`
- `TC-010762`
- `TC-010763`
- `TC-010764`
- `TC-010765`
- `TC-010766`
- `TC-010767`
- `TC-010768`
- `TC-010769`
- `TC-010770`
- `TC-010771`
- `TC-010772`
- `TC-010773`
- `TC-010774`
- `TC-010775`
- `TC-010776`
- `TC-010777`
- `TC-010778`
- `TC-010779`
- `TC-010780`
- `TC-010781`
- `TC-010782`
- `TC-010783`
- `TC-010784`
- `TC-010785`
- `TC-010786`
- `TC-010787`
- `TC-010788`
- `TC-010789`
- `TC-010790`
- `TC-010791`
- `TC-010792`
- `TC-010793`
- `TC-010794`
- `TC-010795`
- `TC-010796`
- `TC-010797`
- `TC-010798`
- `TC-010799`
- `TC-010800`
- `TC-010801`
- `TC-010802`
- `TC-010803`
- `TC-010804`
- `TC-010805`
- `TC-010806`
- `TC-010807`
- `TC-010808`
- `TC-010809`
- `TC-010810`
- `TC-010811`
- `TC-010812`
- `TC-010813`
- `TC-010814`
- `TC-010815`
- `TC-010816`
- `TC-010817`
- `TC-010818`
- `TC-010819`
- `TC-010820`
- `TC-010821`
- `TC-010822`
- `TC-010823`
- `TC-010824`
- `TC-010825`
- `TC-010826`
- `TC-010827`
- `TC-010828`
- `TC-010829`
- `TC-010830`
- `TC-010831`
- `TC-010832`
- `TC-010833`
- `TC-010834`
- `TC-010835`
- `TC-010836`
- `TC-010837`
- `TC-010838`
- `TC-010839`
- `TC-010840`
- `TC-010841`
- `TC-010842`
- `TC-010843`
- `TC-010844`
- `TC-010845`
- `TC-010846`
- `TC-010847`
- `TC-010848`
- `TC-010849`
- `TC-010850`
- `TC-010851`
- `TC-010852`
- `TC-010853`
- `TC-010854`
- `TC-010855`
- `TC-010856`
- `TC-010857`
- `TC-010858`
- `TC-010859`
- `TC-010860`
- `TC-010861`
- `TC-010863`
- `TC-010864`
- `TC-010865`
- `TC-010866`
- `TC-010867`
- `TC-010868`
- `TC-010869`
- `TC-010870`
- `TC-010871`
- `TC-010872`
- `TC-010873`
- `TC-010874`
- `TC-010875`
- `TC-010876`
- `TC-010877`
- `TC-010878`
- `TC-010879`
- `TC-010880`
- `TC-010881`
- `TC-010882`
- `TC-010883`
- `TC-010884`
- `TC-010885`
- `TC-010886`
- `TC-010887`
- `TC-010888`
- `TC-010889`
- `TC-010890`
- `TC-010891`
- `TC-010892`
- `TC-010893`
- `TC-010894`
- `TC-010895`
- `TC-010896`
- `TC-010897`
- `TC-010898`
- `TC-010899`
- `TC-010900`
- `TC-010901`
- `TC-010902`
- `TC-010903`
- `TC-010904`
- `TC-010905`
- `TC-010906`
- `TC-010907`
- `TC-010908`
- `TC-010909`
- `TC-010910`
- `TC-010911`
- `TC-010912`
- `TC-010913`
- `TC-010915`
- `TC-010916`
- `TC-010917`
- `TC-010918`
- `TC-010919`
- `TC-010920`
- `TC-010921`
- `TC-010922`
- `TC-010923`
- `TC-010924`
- `TC-010925`
- `TC-010926`
- `TC-010927`
- `TC-010928`
- `TC-010929`
- `TC-010930`
- `TC-010931`
- `TC-010932`
- `TC-010933`
- `TC-010934`
- `TC-010935`
- `TC-010936`
- `TC-010937`
- `TC-010938`
- `TC-010939`
- `TC-010940`
- `TC-010941`
- `TC-010942`
- `TC-010943`
- `TC-010944`
- `TC-010945`
- `TC-010946`
- `TC-010947`
- `TC-010948`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
