# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-efa3c88ae8` · Filter `full-atl105` · Selection `{"network": ["HSBC_PAYPOINT"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:44:36.906996+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:44:45.140818+00:00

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
| Total scenarios / test cases | 155 / 340 |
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
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018071 |  | PASS | test_data/TD-TC-018071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018072 |  | PASS | test_data/TD-TC-018072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018073 |  | PASS | step 1: test_data/TD-TC-018073.step1.account-verification.json; step 2: test_data/TD-TC-018073.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018074 |  | PASS | test_data/TD-TC-018074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-018083 |  | PASS | test_data/TD-TC-018083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-018084 |  | PASS | test_data/TD-TC-018084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-018085 |  | PASS | step 1: test_data/TD-TC-018085.step1.account-verification.json; step 2: test_data/TD-TC-018085.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-018086 |  | PASS | test_data/TD-TC-018086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-018079 |  | PASS | test_data/TD-TC-018079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-018080 |  | PASS | test_data/TD-TC-018080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-018081 |  | PASS | step 1: test_data/TD-TC-018081.step1.account-verification.json; step 2: test_data/TD-TC-018081.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-018082 |  | PASS | test_data/TD-TC-018082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-018065 |  | PASS | test_data/TD-TC-018065.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-018066 |  | PASS | test_data/TD-TC-018066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-018067 |  | PASS | step 1: test_data/TD-TC-018067.step1.account-verification.json; step 2: test_data/TD-TC-018067.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-018068 |  | PASS | test_data/TD-TC-018068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-018069 |  | PASS | test_data/TD-TC-018069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-018070 |  | PASS | test_data/TD-TC-018070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-018075 |  | PASS | test_data/TD-TC-018075.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-018076 |  | PASS | test_data/TD-TC-018076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-018077 |  | PASS | step 1: test_data/TD-TC-018077.step1.account-verification.json; step 2: test_data/TD-TC-018077.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-018078 |  | PASS | test_data/TD-TC-018078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017963 |  | PASS | test_data/TD-TC-017963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017964 |  | PASS | test_data/TD-TC-017964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017965 |  | PASS | step 1: test_data/TD-TC-017965.step1.auth-only.json; step 2: test_data/TD-TC-017965.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017966 |  | PASS | step 1: test_data/TD-TC-017966.step1.auth-only.json; step 2: test_data/TD-TC-017966.step2.completion.json; step 3: test_data/TD-TC-017966.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017967 |  | PASS | step 1: test_data/TD-TC-017967.step1.auth-only.json; step 2: test_data/TD-TC-017967.step2.completion.json; step 3: test_data/TD-TC-017967.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017968 |  | PASS | step 1: test_data/TD-TC-017968.step1.auth-only.json; step 2: test_data/TD-TC-017968.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017969 |  | PASS | step 1: test_data/TD-TC-017969.step1.auth-only.json; step 2: test_data/TD-TC-017969.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017970 |  | PASS | step 1: test_data/TD-TC-017970.step1.auth-only.json; step 2: test_data/TD-TC-017970.step2.completion.json; step 3: test_data/TD-TC-017970.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017971 |  | PASS | step 1: test_data/TD-TC-017971.step1.auth-only.json; step 2: test_data/TD-TC-017971.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017972 |  | PASS | step 1: test_data/TD-TC-017972.step1.auth-only.json; step 2: test_data/TD-TC-017972.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017973 |  | PASS | test_data/TD-TC-017973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-017996 |  | PASS | test_data/TD-TC-017996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-017997 |  | PASS | test_data/TD-TC-017997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-017998 |  | PASS | step 1: test_data/TD-TC-017998.step1.auth-only.json; step 2: test_data/TD-TC-017998.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-017999 |  | PASS | step 1: test_data/TD-TC-017999.step1.auth-only.json; step 2: test_data/TD-TC-017999.step2.completion.json; step 3: test_data/TD-TC-017999.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018000 |  | PASS | step 1: test_data/TD-TC-018000.step1.auth-only.json; step 2: test_data/TD-TC-018000.step2.completion.json; step 3: test_data/TD-TC-018000.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018001 |  | PASS | step 1: test_data/TD-TC-018001.step1.auth-only.json; step 2: test_data/TD-TC-018001.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018002 |  | PASS | step 1: test_data/TD-TC-018002.step1.auth-only.json; step 2: test_data/TD-TC-018002.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018003 |  | PASS | step 1: test_data/TD-TC-018003.step1.auth-only.json; step 2: test_data/TD-TC-018003.step2.completion.json; step 3: test_data/TD-TC-018003.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018004 |  | PASS | step 1: test_data/TD-TC-018004.step1.auth-only.json; step 2: test_data/TD-TC-018004.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018005 |  | PASS | step 1: test_data/TD-TC-018005.step1.auth-only.json; step 2: test_data/TD-TC-018005.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018006 |  | PASS | test_data/TD-TC-018006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017924 |  | PASS | test_data/TD-TC-017924.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017925 |  | PASS | test_data/TD-TC-017925.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017926 |  | PASS | step 1: test_data/TD-TC-017926.step1.auth-only.json; step 2: test_data/TD-TC-017926.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017927 |  | PASS | step 1: test_data/TD-TC-017927.step1.auth-only.json; step 2: test_data/TD-TC-017927.step2.completion.json; step 3: test_data/TD-TC-017927.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017928 |  | PASS | step 1: test_data/TD-TC-017928.step1.auth-only.json; step 2: test_data/TD-TC-017928.step2.completion.json; step 3: test_data/TD-TC-017928.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017929 |  | PASS | step 1: test_data/TD-TC-017929.step1.auth-only.json; step 2: test_data/TD-TC-017929.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017930 |  | PASS | step 1: test_data/TD-TC-017930.step1.auth-only.json; step 2: test_data/TD-TC-017930.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017931 |  | PASS | step 1: test_data/TD-TC-017931.step1.auth-only.json; step 2: test_data/TD-TC-017931.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017932 |  | PASS | step 1: test_data/TD-TC-017932.step1.auth-only.json; step 2: test_data/TD-TC-017932.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017933 |  | PASS | step 1: test_data/TD-TC-017933.step1.auth-only.json; step 2: test_data/TD-TC-017933.step2.completion.json; step 3: test_data/TD-TC-017933.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017934 |  | PASS | step 1: test_data/TD-TC-017934.step1.auth-only.json; step 2: test_data/TD-TC-017934.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017935 |  | PASS | test_data/TD-TC-017935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-017936 |  | PASS | step 1: test_data/TD-TC-017936.step1.auth-only.json; step 2: test_data/TD-TC-017936.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017938 |  | PASS | test_data/TD-TC-017938.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017939 |  | PASS | test_data/TD-TC-017939.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017940 |  | PASS | step 1: test_data/TD-TC-017940.step1.auth-only.json; step 2: test_data/TD-TC-017940.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017941 |  | PASS | step 1: test_data/TD-TC-017941.step1.auth-only.json; step 2: test_data/TD-TC-017941.step2.completion.json; step 3: test_data/TD-TC-017941.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017942 |  | PASS | step 1: test_data/TD-TC-017942.step1.auth-only.json; step 2: test_data/TD-TC-017942.step2.completion.json; step 3: test_data/TD-TC-017942.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017943 |  | PASS | step 1: test_data/TD-TC-017943.step1.auth-only.json; step 2: test_data/TD-TC-017943.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017944 |  | PASS | step 1: test_data/TD-TC-017944.step1.auth-only.json; step 2: test_data/TD-TC-017944.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017945 |  | PASS | step 1: test_data/TD-TC-017945.step1.auth-only.json; step 2: test_data/TD-TC-017945.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017946 |  | PASS | step 1: test_data/TD-TC-017946.step1.auth-only.json; step 2: test_data/TD-TC-017946.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017947 |  | PASS | step 1: test_data/TD-TC-017947.step1.auth-only.json; step 2: test_data/TD-TC-017947.step2.completion.json; step 3: test_data/TD-TC-017947.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017948 |  | PASS | step 1: test_data/TD-TC-017948.step1.auth-only.json; step 2: test_data/TD-TC-017948.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017949 |  | PASS | test_data/TD-TC-017949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-017950 |  | PASS | step 1: test_data/TD-TC-017950.step1.auth-only.json; step 2: test_data/TD-TC-017950.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017985 |  | PASS | test_data/TD-TC-017985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017986 |  | PASS | test_data/TD-TC-017986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017987 |  | PASS | step 1: test_data/TD-TC-017987.step1.auth-only.json; step 2: test_data/TD-TC-017987.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017988 |  | PASS | step 1: test_data/TD-TC-017988.step1.auth-only.json; step 2: test_data/TD-TC-017988.step2.completion.json; step 3: test_data/TD-TC-017988.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017989 |  | PASS | step 1: test_data/TD-TC-017989.step1.auth-only.json; step 2: test_data/TD-TC-017989.step2.completion.json; step 3: test_data/TD-TC-017989.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017990 |  | PASS | step 1: test_data/TD-TC-017990.step1.auth-only.json; step 2: test_data/TD-TC-017990.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017991 |  | PASS | step 1: test_data/TD-TC-017991.step1.auth-only.json; step 2: test_data/TD-TC-017991.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017992 |  | PASS | step 1: test_data/TD-TC-017992.step1.auth-only.json; step 2: test_data/TD-TC-017992.step2.completion.json; step 3: test_data/TD-TC-017992.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017993 |  | PASS | step 1: test_data/TD-TC-017993.step1.auth-only.json; step 2: test_data/TD-TC-017993.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017994 |  | PASS | step 1: test_data/TD-TC-017994.step1.auth-only.json; step 2: test_data/TD-TC-017994.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-017995 |  | PASS | test_data/TD-TC-017995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017952 |  | PASS | test_data/TD-TC-017952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017953 |  | PASS | test_data/TD-TC-017953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017954 |  | PASS | step 1: test_data/TD-TC-017954.step1.auth-only.json; step 2: test_data/TD-TC-017954.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017955 |  | PASS | step 1: test_data/TD-TC-017955.step1.auth-only.json; step 2: test_data/TD-TC-017955.step2.completion.json; step 3: test_data/TD-TC-017955.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017956 |  | PASS | step 1: test_data/TD-TC-017956.step1.auth-only.json; step 2: test_data/TD-TC-017956.step2.completion.json; step 3: test_data/TD-TC-017956.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017957 |  | PASS | step 1: test_data/TD-TC-017957.step1.auth-only.json; step 2: test_data/TD-TC-017957.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017958 |  | PASS | step 1: test_data/TD-TC-017958.step1.auth-only.json; step 2: test_data/TD-TC-017958.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017959 |  | PASS | step 1: test_data/TD-TC-017959.step1.auth-only.json; step 2: test_data/TD-TC-017959.step2.completion.json; step 3: test_data/TD-TC-017959.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017960 |  | PASS | step 1: test_data/TD-TC-017960.step1.auth-only.json; step 2: test_data/TD-TC-017960.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-017961 |  | PASS | step 1: test_data/TD-TC-017961.step1.auth-only.json; step 2: test_data/TD-TC-017961.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017974 |  | PASS | test_data/TD-TC-017974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017975 |  | PASS | test_data/TD-TC-017975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017976 |  | PASS | step 1: test_data/TD-TC-017976.step1.auth-only.json; step 2: test_data/TD-TC-017976.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017977 |  | PASS | step 1: test_data/TD-TC-017977.step1.auth-only.json; step 2: test_data/TD-TC-017977.step2.completion.json; step 3: test_data/TD-TC-017977.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017978 |  | PASS | step 1: test_data/TD-TC-017978.step1.auth-only.json; step 2: test_data/TD-TC-017978.step2.completion.json; step 3: test_data/TD-TC-017978.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017979 |  | PASS | step 1: test_data/TD-TC-017979.step1.auth-only.json; step 2: test_data/TD-TC-017979.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017980 |  | PASS | step 1: test_data/TD-TC-017980.step1.auth-only.json; step 2: test_data/TD-TC-017980.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017981 |  | PASS | step 1: test_data/TD-TC-017981.step1.auth-only.json; step 2: test_data/TD-TC-017981.step2.completion.json; step 3: test_data/TD-TC-017981.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017982 |  | PASS | step 1: test_data/TD-TC-017982.step1.auth-only.json; step 2: test_data/TD-TC-017982.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017983 |  | PASS | step 1: test_data/TD-TC-017983.step1.auth-only.json; step 2: test_data/TD-TC-017983.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-017984 |  | PASS | test_data/TD-TC-017984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018007 |  | PASS | test_data/TD-TC-018007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018008 |  | PASS | test_data/TD-TC-018008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018009 |  | PASS | step 1: test_data/TD-TC-018009.step1.moto-auth-only.json; step 2: test_data/TD-TC-018009.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018010 |  | PASS | step 1: test_data/TD-TC-018010.step1.moto-auth-only.json; step 2: test_data/TD-TC-018010.step2.completion.json; step 3: test_data/TD-TC-018010.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018011 |  | PASS | step 1: test_data/TD-TC-018011.step1.moto-auth-only.json; step 2: test_data/TD-TC-018011.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018012 |  | PASS | step 1: test_data/TD-TC-018012.step1.moto-auth-only.json; step 2: test_data/TD-TC-018012.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018013 |  | PASS | test_data/TD-TC-018013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018014 |  | PASS | test_data/TD-TC-018014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018015 |  | PASS | test_data/TD-TC-018015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018016 |  | PASS | test_data/TD-TC-018016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018017 |  | PASS | test_data/TD-TC-018017.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018018 |  | PASS | test_data/TD-TC-018018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018019 |  | PASS | test_data/TD-TC-018019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-018020 |  | PASS | test_data/TD-TC-018020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017913 |  | PASS | test_data/TD-TC-017913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017914 |  | PASS | test_data/TD-TC-017914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017915 |  | PASS | step 1: test_data/TD-TC-017915.step1.moto-purchase.json; step 2: test_data/TD-TC-017915.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017916 |  | PASS | step 1: test_data/TD-TC-017916.step1.moto-purchase.json; step 2: test_data/TD-TC-017916.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017917 |  | PASS | step 1: test_data/TD-TC-017917.step1.moto-purchase.json; step 2: test_data/TD-TC-017917.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017918 |  | PASS | step 1: test_data/TD-TC-017918.step1.moto-purchase.json; step 2: test_data/TD-TC-017918.step2.timeout-reversal.json; step 3: test_data/TD-TC-017918.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017919 |  | PASS | step 1: test_data/TD-TC-017919.step1.moto-purchase.json; step 2: test_data/TD-TC-017919.step2.moto-reversal.json; step 3: test_data/TD-TC-017919.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017920 |  | PASS | step 1: test_data/TD-TC-017920.step1.moto-purchase.json; step 2: test_data/TD-TC-017920.step2.timeout-reversal.json; step 3: test_data/TD-TC-017920.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017921 |  | PASS | step 1: test_data/TD-TC-017921.step1.moto-purchase.json; step 2: test_data/TD-TC-017921.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017922 |  | PASS | test_data/TD-TC-017922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-017923 |  | PASS | test_data/TD-TC-017923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017787 |  | PASS | test_data/TD-TC-017787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017788 |  | PASS | test_data/TD-TC-017788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017790 |  | PASS | test_data/TD-TC-017790.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017791 |  | PASS | test_data/TD-TC-017791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017792 |  | PASS | test_data/TD-TC-017792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017794 |  | PASS | test_data/TD-TC-017794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017795 |  | PASS | test_data/TD-TC-017795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017799 |  | PASS | test_data/TD-TC-017799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017800 |  | PASS | test_data/TD-TC-017800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017801 |  | PASS | test_data/TD-TC-017801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017802 |  | PASS | step 1: test_data/TD-TC-017802.step1.purchase.json; step 2: test_data/TD-TC-017802.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017803 |  | PASS | step 1: test_data/TD-TC-017803.step1.purchase.json; step 2: test_data/TD-TC-017803.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017804 |  | PASS | step 1: test_data/TD-TC-017804.step1.purchase.json; step 2: test_data/TD-TC-017804.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017805 |  | PASS | step 1: test_data/TD-TC-017805.step1.purchase.json; step 2: test_data/TD-TC-017805.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017806 |  | PASS | step 1: test_data/TD-TC-017806.step1.purchase.json; step 2: test_data/TD-TC-017806.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017807 |  | PASS | step 1: test_data/TD-TC-017807.step1.purchase.json; step 2: test_data/TD-TC-017807.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017808 |  | PASS | step 1: test_data/TD-TC-017808.step1.purchase.json; step 2: test_data/TD-TC-017808.step2.timeout-reversal.json; step 3: test_data/TD-TC-017808.step3.timeout-reversal.json; step 4: test_data/TD-TC-017808.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017809 |  | PASS | step 1: test_data/TD-TC-017809.step1.purchase.json; step 2: test_data/TD-TC-017809.step2.reversal.json; step 3: test_data/TD-TC-017809.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017810 |  | PASS | step 1: test_data/TD-TC-017810.step1.purchase.json; step 2: test_data/TD-TC-017810.step2.timeout-reversal.json; step 3: test_data/TD-TC-017810.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017811 |  | PASS | step 1: test_data/TD-TC-017811.step1.purchase.json; step 2: test_data/TD-TC-017811.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017814 |  | PASS | test_data/TD-TC-017814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017815 |  | PASS | test_data/TD-TC-017815.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017817 |  | PASS | test_data/TD-TC-017817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017881 |  | PASS | test_data/TD-TC-017881.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017882 |  | PASS | test_data/TD-TC-017882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017884 |  | PASS | test_data/TD-TC-017884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017885 |  | PASS | test_data/TD-TC-017885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017886 |  | PASS | test_data/TD-TC-017886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017888 |  | PASS | test_data/TD-TC-017888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017889 |  | PASS | test_data/TD-TC-017889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017893 |  | PASS | test_data/TD-TC-017893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017894 |  | PASS | test_data/TD-TC-017894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017895 |  | PASS | test_data/TD-TC-017895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017896 |  | PASS | test_data/TD-TC-017896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017897 |  | PASS | step 1: test_data/TD-TC-017897.step1.purchase.json; step 2: test_data/TD-TC-017897.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017898 |  | PASS | step 1: test_data/TD-TC-017898.step1.purchase.json; step 2: test_data/TD-TC-017898.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017899 |  | PASS | step 1: test_data/TD-TC-017899.step1.purchase.json; step 2: test_data/TD-TC-017899.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017900 |  | PASS | step 1: test_data/TD-TC-017900.step1.purchase.json; step 2: test_data/TD-TC-017900.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017901 |  | PASS | step 1: test_data/TD-TC-017901.step1.purchase.json; step 2: test_data/TD-TC-017901.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017902 |  | PASS | step 1: test_data/TD-TC-017902.step1.purchase.json; step 2: test_data/TD-TC-017902.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017903 |  | PASS | step 1: test_data/TD-TC-017903.step1.purchase.json; step 2: test_data/TD-TC-017903.step2.timeout-reversal.json; step 3: test_data/TD-TC-017903.step3.timeout-reversal.json; step 4: test_data/TD-TC-017903.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017904 |  | PASS | step 1: test_data/TD-TC-017904.step1.purchase.json; step 2: test_data/TD-TC-017904.step2.reversal.json; step 3: test_data/TD-TC-017904.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017905 |  | PASS | step 1: test_data/TD-TC-017905.step1.purchase.json; step 2: test_data/TD-TC-017905.step2.timeout-reversal.json; step 3: test_data/TD-TC-017905.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017906 |  | PASS | step 1: test_data/TD-TC-017906.step1.purchase.json; step 2: test_data/TD-TC-017906.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017909 |  | PASS | test_data/TD-TC-017909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017910 |  | PASS | test_data/TD-TC-017910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017912 |  | PASS | test_data/TD-TC-017912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017686 |  | PASS | test_data/TD-TC-017686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017687 |  | PASS | test_data/TD-TC-017687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017689 |  | PASS | test_data/TD-TC-017689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017690 |  | PASS | test_data/TD-TC-017690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017691 |  | PASS | test_data/TD-TC-017691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017693 |  | PASS | test_data/TD-TC-017693.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017694 |  | PASS | test_data/TD-TC-017694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017698 |  | PASS | test_data/TD-TC-017698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017699 |  | PASS | test_data/TD-TC-017699.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017700 |  | PASS | test_data/TD-TC-017700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017701 |  | PASS | test_data/TD-TC-017701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017703 |  | PASS | step 1: test_data/TD-TC-017703.step1.purchase.json; step 2: test_data/TD-TC-017703.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017704 |  | PASS | step 1: test_data/TD-TC-017704.step1.purchase.json; step 2: test_data/TD-TC-017704.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017705 |  | PASS | step 1: test_data/TD-TC-017705.step1.purchase.json; step 2: test_data/TD-TC-017705.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017706 |  | PASS | step 1: test_data/TD-TC-017706.step1.purchase.json; step 2: test_data/TD-TC-017706.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017707 |  | PASS | step 1: test_data/TD-TC-017707.step1.purchase.json; step 2: test_data/TD-TC-017707.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017708 |  | PASS | step 1: test_data/TD-TC-017708.step1.purchase.json; step 2: test_data/TD-TC-017708.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017709 |  | PASS | step 1: test_data/TD-TC-017709.step1.purchase.json; step 2: test_data/TD-TC-017709.step2.timeout-reversal.json; step 3: test_data/TD-TC-017709.step3.timeout-reversal.json; step 4: test_data/TD-TC-017709.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017710 |  | PASS | step 1: test_data/TD-TC-017710.step1.purchase.json; step 2: test_data/TD-TC-017710.step2.reversal.json; step 3: test_data/TD-TC-017710.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017711 |  | PASS | step 1: test_data/TD-TC-017711.step1.purchase.json; step 2: test_data/TD-TC-017711.step2.timeout-reversal.json; step 3: test_data/TD-TC-017711.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017712 |  | PASS | step 1: test_data/TD-TC-017712.step1.purchase.json; step 2: test_data/TD-TC-017712.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017716 |  | PASS | test_data/TD-TC-017716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-017718 |  | PASS | test_data/TD-TC-017718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018091 |  | PASS | test_data/TD-TC-018091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-018093 |  | PASS | test_data/TD-TC-018093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017719 |  | PASS | test_data/TD-TC-017719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017720 |  | PASS | test_data/TD-TC-017720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017722 |  | PASS | test_data/TD-TC-017722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017723 |  | PASS | test_data/TD-TC-017723.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017724 |  | PASS | test_data/TD-TC-017724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017726 |  | PASS | test_data/TD-TC-017726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017727 |  | PASS | test_data/TD-TC-017727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017731 |  | PASS | test_data/TD-TC-017731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017732 |  | PASS | test_data/TD-TC-017732.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017733 |  | PASS | test_data/TD-TC-017733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017735 |  | PASS | step 1: test_data/TD-TC-017735.step1.purchase.json; step 2: test_data/TD-TC-017735.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017736 |  | PASS | step 1: test_data/TD-TC-017736.step1.purchase.json; step 2: test_data/TD-TC-017736.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017737 |  | PASS | step 1: test_data/TD-TC-017737.step1.purchase.json; step 2: test_data/TD-TC-017737.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017738 |  | PASS | step 1: test_data/TD-TC-017738.step1.purchase.json; step 2: test_data/TD-TC-017738.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017739 |  | PASS | step 1: test_data/TD-TC-017739.step1.purchase.json; step 2: test_data/TD-TC-017739.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017740 |  | PASS | step 1: test_data/TD-TC-017740.step1.purchase.json; step 2: test_data/TD-TC-017740.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017741 |  | PASS | step 1: test_data/TD-TC-017741.step1.purchase.json; step 2: test_data/TD-TC-017741.step2.timeout-reversal.json; step 3: test_data/TD-TC-017741.step3.timeout-reversal.json; step 4: test_data/TD-TC-017741.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017742 |  | PASS | step 1: test_data/TD-TC-017742.step1.purchase.json; step 2: test_data/TD-TC-017742.step2.reversal.json; step 3: test_data/TD-TC-017742.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017743 |  | PASS | step 1: test_data/TD-TC-017743.step1.purchase.json; step 2: test_data/TD-TC-017743.step2.timeout-reversal.json; step 3: test_data/TD-TC-017743.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017744 |  | PASS | step 1: test_data/TD-TC-017744.step1.purchase.json; step 2: test_data/TD-TC-017744.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017748 |  | PASS | test_data/TD-TC-017748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-017750 |  | PASS | test_data/TD-TC-017750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018090 |  | PASS | test_data/TD-TC-018090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017850 |  | PASS | test_data/TD-TC-017850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017851 |  | PASS | test_data/TD-TC-017851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017853 |  | PASS | test_data/TD-TC-017853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017854 |  | PASS | test_data/TD-TC-017854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017855 |  | PASS | test_data/TD-TC-017855.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017857 |  | PASS | test_data/TD-TC-017857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017858 |  | PASS | test_data/TD-TC-017858.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017862 |  | PASS | test_data/TD-TC-017862.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017863 |  | PASS | test_data/TD-TC-017863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017864 |  | PASS | test_data/TD-TC-017864.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017865 |  | PASS | step 1: test_data/TD-TC-017865.step1.purchase.json; step 2: test_data/TD-TC-017865.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017866 |  | PASS | step 1: test_data/TD-TC-017866.step1.purchase.json; step 2: test_data/TD-TC-017866.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017867 |  | PASS | step 1: test_data/TD-TC-017867.step1.purchase.json; step 2: test_data/TD-TC-017867.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017868 |  | PASS | step 1: test_data/TD-TC-017868.step1.purchase.json; step 2: test_data/TD-TC-017868.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017869 |  | PASS | step 1: test_data/TD-TC-017869.step1.purchase.json; step 2: test_data/TD-TC-017869.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017870 |  | PASS | step 1: test_data/TD-TC-017870.step1.purchase.json; step 2: test_data/TD-TC-017870.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017871 |  | PASS | step 1: test_data/TD-TC-017871.step1.purchase.json; step 2: test_data/TD-TC-017871.step2.timeout-reversal.json; step 3: test_data/TD-TC-017871.step3.timeout-reversal.json; step 4: test_data/TD-TC-017871.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017872 |  | PASS | step 1: test_data/TD-TC-017872.step1.purchase.json; step 2: test_data/TD-TC-017872.step2.reversal.json; step 3: test_data/TD-TC-017872.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017873 |  | PASS | step 1: test_data/TD-TC-017873.step1.purchase.json; step 2: test_data/TD-TC-017873.step2.timeout-reversal.json; step 3: test_data/TD-TC-017873.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017874 |  | PASS | step 1: test_data/TD-TC-017874.step1.purchase.json; step 2: test_data/TD-TC-017874.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017877 |  | PASS | test_data/TD-TC-017877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017878 |  | PASS | test_data/TD-TC-017878.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-017880 |  | PASS | test_data/TD-TC-017880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017751 |  | PASS | test_data/TD-TC-017751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017752 |  | PASS | test_data/TD-TC-017752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017754 |  | PASS | test_data/TD-TC-017754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017755 |  | PASS | test_data/TD-TC-017755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017756 |  | PASS | test_data/TD-TC-017756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017758 |  | PASS | test_data/TD-TC-017758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017759 |  | PASS | test_data/TD-TC-017759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017763 |  | PASS | test_data/TD-TC-017763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017764 |  | PASS | test_data/TD-TC-017764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017765 |  | PASS | test_data/TD-TC-017765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017766 |  | PASS | test_data/TD-TC-017766.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017767 |  | PASS | test_data/TD-TC-017767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017768 |  | PASS | test_data/TD-TC-017768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017769 |  | PASS | step 1: test_data/TD-TC-017769.step1.purchase.json; step 2: test_data/TD-TC-017769.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017770 |  | PASS | step 1: test_data/TD-TC-017770.step1.purchase.json; step 2: test_data/TD-TC-017770.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017771 |  | PASS | step 1: test_data/TD-TC-017771.step1.purchase.json; step 2: test_data/TD-TC-017771.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017772 |  | PASS | step 1: test_data/TD-TC-017772.step1.purchase.json; step 2: test_data/TD-TC-017772.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017773 |  | PASS | step 1: test_data/TD-TC-017773.step1.purchase.json; step 2: test_data/TD-TC-017773.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017774 |  | PASS | step 1: test_data/TD-TC-017774.step1.purchase.json; step 2: test_data/TD-TC-017774.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017775 |  | PASS | step 1: test_data/TD-TC-017775.step1.purchase.json; step 2: test_data/TD-TC-017775.step2.timeout-reversal.json; step 3: test_data/TD-TC-017775.step3.timeout-reversal.json; step 4: test_data/TD-TC-017775.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017776 |  | PASS | step 1: test_data/TD-TC-017776.step1.purchase.json; step 2: test_data/TD-TC-017776.step2.reversal.json; step 3: test_data/TD-TC-017776.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017777 |  | PASS | step 1: test_data/TD-TC-017777.step1.purchase.json; step 2: test_data/TD-TC-017777.step2.timeout-reversal.json; step 3: test_data/TD-TC-017777.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017778 |  | PASS | step 1: test_data/TD-TC-017778.step1.purchase.json; step 2: test_data/TD-TC-017778.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017782 |  | PASS | test_data/TD-TC-017782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017784 |  | PASS | test_data/TD-TC-017784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017785 |  | PASS | test_data/TD-TC-017785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017786 |  | PASS | test_data/TD-TC-017786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017818 |  | PASS | test_data/TD-TC-017818.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017819 |  | PASS | test_data/TD-TC-017819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017821 |  | PASS | test_data/TD-TC-017821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017822 |  | PASS | test_data/TD-TC-017822.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017823 |  | PASS | test_data/TD-TC-017823.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017825 |  | PASS | test_data/TD-TC-017825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017826 |  | PASS | test_data/TD-TC-017826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017830 |  | PASS | test_data/TD-TC-017830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017831 |  | PASS | test_data/TD-TC-017831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017832 |  | PASS | test_data/TD-TC-017832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017833 |  | PASS | test_data/TD-TC-017833.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017834 |  | PASS | step 1: test_data/TD-TC-017834.step1.purchase.json; step 2: test_data/TD-TC-017834.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017835 |  | PASS | step 1: test_data/TD-TC-017835.step1.purchase.json; step 2: test_data/TD-TC-017835.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017836 |  | PASS | step 1: test_data/TD-TC-017836.step1.purchase.json; step 2: test_data/TD-TC-017836.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017837 |  | PASS | step 1: test_data/TD-TC-017837.step1.purchase.json; step 2: test_data/TD-TC-017837.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017838 |  | PASS | step 1: test_data/TD-TC-017838.step1.purchase.json; step 2: test_data/TD-TC-017838.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017839 |  | PASS | step 1: test_data/TD-TC-017839.step1.purchase.json; step 2: test_data/TD-TC-017839.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017840 |  | PASS | step 1: test_data/TD-TC-017840.step1.purchase.json; step 2: test_data/TD-TC-017840.step2.timeout-reversal.json; step 3: test_data/TD-TC-017840.step3.timeout-reversal.json; step 4: test_data/TD-TC-017840.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017841 |  | PASS | step 1: test_data/TD-TC-017841.step1.purchase.json; step 2: test_data/TD-TC-017841.step2.reversal.json; step 3: test_data/TD-TC-017841.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017842 |  | PASS | step 1: test_data/TD-TC-017842.step1.purchase.json; step 2: test_data/TD-TC-017842.step2.timeout-reversal.json; step 3: test_data/TD-TC-017842.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017843 |  | PASS | step 1: test_data/TD-TC-017843.step1.purchase.json; step 2: test_data/TD-TC-017843.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017846 |  | PASS | test_data/TD-TC-017846.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017847 |  | PASS | test_data/TD-TC-017847.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-017849 |  | PASS | test_data/TD-TC-017849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018041 |  | PASS | test_data/TD-TC-018041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018042 |  | PASS | test_data/TD-TC-018042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018043 |  | PASS | step 1: test_data/TD-TC-018043.step1.return.json; step 2: test_data/TD-TC-018043.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018044 |  | PASS | step 1: test_data/TD-TC-018044.step1.return.json; step 2: test_data/TD-TC-018044.step2.void-return.json; step 3: test_data/TD-TC-018044.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018045 |  | PASS | step 1: test_data/TD-TC-018045.step1.return.json; step 2: test_data/TD-TC-018045.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018046 |  | PASS | test_data/TD-TC-018046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018059 |  | PASS | test_data/TD-TC-018059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018060 |  | PASS | test_data/TD-TC-018060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018061 |  | PASS | step 1: test_data/TD-TC-018061.step1.return.json; step 2: test_data/TD-TC-018061.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018062 |  | PASS | step 1: test_data/TD-TC-018062.step1.return.json; step 2: test_data/TD-TC-018062.step2.void-return.json; step 3: test_data/TD-TC-018062.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018063 |  | PASS | step 1: test_data/TD-TC-018063.step1.return.json; step 2: test_data/TD-TC-018063.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018064 |  | PASS | test_data/TD-TC-018064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018021 |  | PASS | test_data/TD-TC-018021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018022 |  | PASS | test_data/TD-TC-018022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018023 |  | PASS | step 1: test_data/TD-TC-018023.step1.return.json; step 2: test_data/TD-TC-018023.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018024 |  | PASS | step 1: test_data/TD-TC-018024.step1.return.json; step 2: test_data/TD-TC-018024.step2.void-return.json; step 3: test_data/TD-TC-018024.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018025 |  | PASS | step 1: test_data/TD-TC-018025.step1.return.json; step 2: test_data/TD-TC-018025.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018026 |  | PASS | test_data/TD-TC-018026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018088 |  | PASS | test_data/TD-TC-018088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018089 |  | PASS | test_data/TD-TC-018089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT | business_scenario | request | TC-018092 |  | PASS | test_data/TD-TC-018092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018028 |  | PASS | test_data/TD-TC-018028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018029 |  | PASS | test_data/TD-TC-018029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018030 |  | PASS | step 1: test_data/TD-TC-018030.step1.return.json; step 2: test_data/TD-TC-018030.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018031 |  | PASS | step 1: test_data/TD-TC-018031.step1.return.json; step 2: test_data/TD-TC-018031.step2.void-return.json; step 3: test_data/TD-TC-018031.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018032 |  | PASS | step 1: test_data/TD-TC-018032.step1.return.json; step 2: test_data/TD-TC-018032.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018033 |  | PASS | test_data/TD-TC-018033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK | business_scenario | request | TC-018053 |  | PASS | test_data/TD-TC-018053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK | business_scenario | request | TC-018054 |  | PASS | test_data/TD-TC-018054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK | business_scenario | request | TC-018055 |  | PASS | step 1: test_data/TD-TC-018055.step1.return.json; step 2: test_data/TD-TC-018055.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK | business_scenario | request | TC-018056 |  | PASS | step 1: test_data/TD-TC-018056.step1.return.json; step 2: test_data/TD-TC-018056.step2.void-return.json; step 3: test_data/TD-TC-018056.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK | business_scenario | request | TC-018057 |  | PASS | step 1: test_data/TD-TC-018057.step1.return.json; step 2: test_data/TD-TC-018057.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK | business_scenario | request | TC-018058 |  | PASS | test_data/TD-TC-018058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-018035 |  | PASS | test_data/TD-TC-018035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-018036 |  | PASS | test_data/TD-TC-018036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-018037 |  | PASS | step 1: test_data/TD-TC-018037.step1.return.json; step 2: test_data/TD-TC-018037.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-018038 |  | PASS | step 1: test_data/TD-TC-018038.step1.return.json; step 2: test_data/TD-TC-018038.step2.void-return.json; step 3: test_data/TD-TC-018038.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-018039 |  | PASS | step 1: test_data/TD-TC-018039.step1.return.json; step 2: test_data/TD-TC-018039.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-018047 |  | PASS | test_data/TD-TC-018047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-018048 |  | PASS | test_data/TD-TC-018048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-018049 |  | PASS | step 1: test_data/TD-TC-018049.step1.return.json; step 2: test_data/TD-TC-018049.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-018050 |  | PASS | step 1: test_data/TD-TC-018050.step1.return.json; step 2: test_data/TD-TC-018050.step2.void-return.json; step 3: test_data/TD-TC-018050.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-018051 |  | PASS | step 1: test_data/TD-TC-018051.step1.return.json; step 2: test_data/TD-TC-018051.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-018052 |  | PASS | test_data/TD-TC-018052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-1E36FEB7 | BUYPASS ATL105 HSBC PayPoint Proprietary | TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-1E36FEB7 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 HSBC PayPoint Proprietary
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018071** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe — TC-018071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018071.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018072** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe — TC-018072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018072.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018073** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe — TC-018073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018073.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-018073.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018073.step2.totals.json`
  - **TC-018074** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe — TC-018074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018074.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018083** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device — TC-018083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018083.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018084** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device — TC-018084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018084.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018085** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device — TC-018085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018085.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-018085.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018085.step2.totals.json`
  - **TC-018086** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device — TC-018086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018086.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018079** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback — TC-018079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018079.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018080** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback — TC-018080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018080.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018081** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback — TC-018081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018081.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-018081.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018081.step2.totals.json`
  - **TC-018082** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback — TC-018082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018065** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe — TC-018065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018065.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018066** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe — TC-018066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018066.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018067** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe — TC-018067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018067.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-018067.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018067.step2.totals.json`
  - **TC-018068** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe — TC-018068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018068.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018069** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe — TC-018069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018069.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018070** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe — TC-018070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018070.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018075** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed — TC-018075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018075.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018076** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed — TC-018076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018076.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018077** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed — TC-018077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018077.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-018077.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018077.step2.totals.json`
  - **TC-018078** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed — TC-018078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018078.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017963** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017963.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017964** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017964.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017965** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017965.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017965.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017965.step2.completion.json`
  - **TC-017966** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017966.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017966.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017966.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017966.step3.reversal.json`
  - **TC-017967** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017967.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017967.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017967.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017967.step3.timeout-reversal.json`
  - **TC-017968** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017968.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017968.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017968.step2.completion.json`
  - **TC-017969** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017969.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017969.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017969.step2.completion.json`
  - **TC-017970** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017970.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017970.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017970.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017970.step3.totals.json`
  - **TC-017971** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017971.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017971.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017971.step2.totals.json`
  - **TC-017972** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017972.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017972.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017972.step2.completion.json`
  - **TC-017973** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe — TC-017973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017973.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017996** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-017996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017996.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017997** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-017997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017997.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017998** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-017998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017998.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017998.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017998.step2.completion.json`
  - **TC-017999** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-017999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017999.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017999.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017999.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017999.step3.reversal.json`
  - **TC-018000** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018000.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018000.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018000.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018000.step3.timeout-reversal.json`
  - **TC-018001** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018001.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018001.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018001.step2.completion.json`
  - **TC-018002** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018002.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018002.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018002.step2.completion.json`
  - **TC-018003** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018003.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018003.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018003.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018003.step3.totals.json`
  - **TC-018004** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018004.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018004.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018004.step2.totals.json`
  - **TC-018005** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018005.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018005.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018005.step2.completion.json`
  - **TC-018006** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-018006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018006.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017924** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017924.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017925** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017925.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017926** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017926.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017926.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017926.step2.completion.json`
  - **TC-017927** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017927.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017927.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017927.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017927.step3.reversal.json`
  - **TC-017928** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017928.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017928.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017928.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017928.step3.timeout-reversal.json`
  - **TC-017929** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017929.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017929.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017929.step2.completion.json`
  - **TC-017930** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017930.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017930.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017930.step2.completion.json`
  - **TC-017931** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017931.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017931.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017931.step2.completion.json`
  - **TC-017932** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017932.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017932.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017932.step2.completion.json`
  - **TC-017933** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017933.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017933.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017933.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017933.step3.totals.json`
  - **TC-017934** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017934.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017934.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017934.step2.totals.json`
  - **TC-017935** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017935.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017936** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip — TC-017936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017936.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017936.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017936.step2.completion.json`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017938** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017938.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017939** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017939.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017940** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017940.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017940.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017940.step2.completion.json`
  - **TC-017941** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017941.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017941.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017941.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017941.step3.reversal.json`
  - **TC-017942** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017942.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017942.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017942.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017942.step3.timeout-reversal.json`
  - **TC-017943** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017943.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017943.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017943.step2.completion.json`
  - **TC-017944** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017944.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017944.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017944.step2.completion.json`
  - **TC-017945** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017945.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017945.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017945.step2.completion.json`
  - **TC-017946** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017946.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017946.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017946.step2.completion.json`
  - **TC-017947** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017947.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017947.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017947.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017947.step3.totals.json`
  - **TC-017948** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017948.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017948.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017948.step2.totals.json`
  - **TC-017949** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017949.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017950** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip — TC-017950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017950.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017950.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017950.step2.completion.json`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017985** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017985.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017986** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017986.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017987** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017987.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017987.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017987.step2.completion.json`
  - **TC-017988** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017988.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017988.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017988.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017988.step3.reversal.json`
  - **TC-017989** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017989.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017989.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017989.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017989.step3.timeout-reversal.json`
  - **TC-017990** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017990.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017990.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017990.step2.completion.json`
  - **TC-017991** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017991.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017991.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017991.step2.completion.json`
  - **TC-017992** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017992.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017992.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017992.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017992.step3.totals.json`
  - **TC-017993** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017993.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017993.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017993.step2.totals.json`
  - **TC-017994** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017994.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017994.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017994.step2.completion.json`
  - **TC-017995** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback — TC-017995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017995.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017952** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017952.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017953** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017953.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017954** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017954.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017954.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017954.step2.completion.json`
  - **TC-017955** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017955.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017955.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017955.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017955.step3.reversal.json`
  - **TC-017956** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017956.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017956.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017956.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017956.step3.timeout-reversal.json`
  - **TC-017957** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017957.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017957.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017957.step2.completion.json`
  - **TC-017958** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017958.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017958.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017958.step2.completion.json`
  - **TC-017959** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017959.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017959.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017959.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017959.step3.totals.json`
  - **TC-017960** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017960.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017960.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017960.step2.totals.json`
  - **TC-017961** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe — TC-017961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017961.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017961.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017961.step2.completion.json`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017974** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017974.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017975** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017975.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017976** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017976.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017976.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017976.step2.completion.json`
  - **TC-017977** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017977.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017977.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017977.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-017977.step3.reversal.json`
  - **TC-017978** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017978.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017978.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017978.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017978.step3.timeout-reversal.json`
  - **TC-017979** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017979.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017979.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017979.step2.completion.json`
  - **TC-017980** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017980.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017980.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017980.step2.completion.json`
  - **TC-017981** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017981.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017981.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017981.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017981.step3.totals.json`
  - **TC-017982** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017982.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017982.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017982.step2.totals.json`
  - **TC-017983** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017983.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-017983.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-017983.step2.completion.json`
  - **TC-017984** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed — TC-017984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017984.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018007** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018007.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018008** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018008.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018009** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018009.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-018009.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-018009.step2.completion.json`
  - **TC-018010** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018010.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-018010.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-018010.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018010.step3.totals.json`
  - **TC-018011** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018011.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-018011.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018011.step2.totals.json`
  - **TC-018012** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018012.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-018012.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-018012.step2.completion.json`
  - **TC-018013** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018013.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018014** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018014.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018015** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018015.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018016** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018016.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018017** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018017.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018018** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018018.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018019** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018019.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018020** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-018020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018020.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017913** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017913.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017914** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017914.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017915** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017915.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017915.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-017915.step2.moto-reversal.json`
  - **TC-017916** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017916.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017916.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017916.step2.timeout-reversal.json`
  - **TC-017917** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017917.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017917.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017917.step2.timeout-reversal.json`
  - **TC-017918** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017918.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017918.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017918.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017918.step3.moto-purchase.json`
  - **TC-017919** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017919.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017919.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-017919.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017919.step3.totals.json`
  - **TC-017920** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017920.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017920.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017920.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017920.step3.totals.json`
  - **TC-017921** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017921.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-017921.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017921.step2.totals.json`
  - **TC-017922** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017922.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017923** — BUYPASS ATL105 HSBC PayPoint Proprietary Mail/Phone Purchase – Manual / Keyed — TC-017923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017923.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017787** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017787.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017788** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017788.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017790** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017790.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017791** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017791.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017792** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017792.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017794** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017794.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017795** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017795.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017799** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017799.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017800** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017800.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017801** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017801.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017802** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017802.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017802.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017802.step2.reversal.json`
  - **TC-017803** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017803.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017803.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017803.step2.timeout-reversal.json`
  - **TC-017804** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017804.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017804.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017804.step2.void.json`
  - **TC-017805** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017805.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017805.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017805.step2.timeout-reversal.json`
  - **TC-017806** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017806.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017806.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017806.step2.split-tender.json`
  - **TC-017807** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017807.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017807.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017807.step2.timeout-reversal.json`
  - **TC-017808** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017808.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017808.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017808.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017808.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017808.step4.timeout-reversal.json`
  - **TC-017809** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017809.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017809.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017809.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017809.step3.totals.json`
  - **TC-017810** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017810.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017810.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017810.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017810.step3.totals.json`
  - **TC-017811** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017811.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017811.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017811.step2.totals.json`
  - **TC-017814** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017814.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017815** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017815.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017817** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-017817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017817.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017881** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017881.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017882** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017882.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017884** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017884.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017885** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017885.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017886** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017886.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017888** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017888.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017889** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017889.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017893** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017893.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017894** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017894.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017895** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017895.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017896** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017896.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017897** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017897.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017897.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017897.step2.reversal.json`
  - **TC-017898** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017898.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017898.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017898.step2.timeout-reversal.json`
  - **TC-017899** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017899.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017899.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017899.step2.void.json`
  - **TC-017900** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017900.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017900.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017900.step2.timeout-reversal.json`
  - **TC-017901** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017901.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017901.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017901.step2.split-tender.json`
  - **TC-017902** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017902.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017902.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017902.step2.timeout-reversal.json`
  - **TC-017903** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017903.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017903.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017903.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017903.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017903.step4.timeout-reversal.json`
  - **TC-017904** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017904.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017904.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017904.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017904.step3.totals.json`
  - **TC-017905** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017905.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017905.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017905.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017905.step3.totals.json`
  - **TC-017906** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017906.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017906.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017906.step2.totals.json`
  - **TC-017909** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017909.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017910** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017910.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017912** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-017912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017912.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017686** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017686.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017687** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017687.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017689** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017689.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017690** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017690.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017691** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017691.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017693** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017693.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017694** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017694.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017698** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017698.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017699** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017699.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017700** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017700.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017701** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017701.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017703** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017703.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017703.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017703.step2.reversal.json`
  - **TC-017704** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017704.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017704.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017704.step2.timeout-reversal.json`
  - **TC-017705** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017705.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017705.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017705.step2.void.json`
  - **TC-017706** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017706.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017706.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017706.step2.timeout-reversal.json`
  - **TC-017707** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017707.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017707.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017707.step2.split-tender.json`
  - **TC-017708** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017708.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017708.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017708.step2.timeout-reversal.json`
  - **TC-017709** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017709.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017709.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017709.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017709.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017709.step4.timeout-reversal.json`
  - **TC-017710** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017710.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017710.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017710.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017710.step3.totals.json`
  - **TC-017711** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017711.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017711.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017711.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017711.step3.totals.json`
  - **TC-017712** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017712.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017712.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017712.step2.totals.json`
  - **TC-017716** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017716.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017718** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-017718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017718.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018091** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-018091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018091.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018093** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip — TC-018093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018093.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017719** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017719.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017720** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017720.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017722** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017722.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017723** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017723.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017724** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017724.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017726** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017726.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017727** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017727.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017731** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017731.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017732** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017732.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017733** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017733.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017735** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017735.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017735.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017735.step2.reversal.json`
  - **TC-017736** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017736.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017736.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017736.step2.timeout-reversal.json`
  - **TC-017737** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017737.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017737.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017737.step2.void.json`
  - **TC-017738** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017738.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017738.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017738.step2.timeout-reversal.json`
  - **TC-017739** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017739.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017739.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017739.step2.split-tender.json`
  - **TC-017740** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017740.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017740.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017740.step2.timeout-reversal.json`
  - **TC-017741** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017741.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017741.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017741.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017741.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017741.step4.timeout-reversal.json`
  - **TC-017742** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017742.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017742.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017742.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017742.step3.totals.json`
  - **TC-017743** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017743.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017743.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017743.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017743.step3.totals.json`
  - **TC-017744** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017744.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017744.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017744.step2.totals.json`
  - **TC-017748** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017748.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017750** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-017750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017750.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018090** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip — TC-018090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018090.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017850** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017850.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017851** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017851.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017853** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017853.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017854** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017854.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017855** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017855.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017857** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017857.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017858** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017858.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017862** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017862.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017863** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017863.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017864** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017864.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017865** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017865.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017865.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017865.step2.reversal.json`
  - **TC-017866** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017866.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017866.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017866.step2.timeout-reversal.json`
  - **TC-017867** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017867.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017867.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017867.step2.void.json`
  - **TC-017868** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017868.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017868.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017868.step2.timeout-reversal.json`
  - **TC-017869** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017869.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017869.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017869.step2.split-tender.json`
  - **TC-017870** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017870.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017870.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017870.step2.timeout-reversal.json`
  - **TC-017871** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017871.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017871.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017871.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017871.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017871.step4.timeout-reversal.json`
  - **TC-017872** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017872.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017872.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017872.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017872.step3.totals.json`
  - **TC-017873** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017873.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017873.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017873.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017873.step3.totals.json`
  - **TC-017874** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017874.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017874.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017874.step2.totals.json`
  - **TC-017877** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017877.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017878** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017878.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017880** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback — TC-017880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017880.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017751** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017751.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017752** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017752.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017754** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017754.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017755** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017755.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017756** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017756.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017758** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017758.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017759** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017759.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017763** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017763.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017764** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017764.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017765** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017765.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017766** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017766.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017767** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017767.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017768** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017768.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017769** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017769.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017769.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017769.step2.reversal.json`
  - **TC-017770** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017770.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017770.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017770.step2.timeout-reversal.json`
  - **TC-017771** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017771.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017771.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017771.step2.void.json`
  - **TC-017772** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017772.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017772.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017772.step2.timeout-reversal.json`
  - **TC-017773** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017773.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017773.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017773.step2.split-tender.json`
  - **TC-017774** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017774.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017774.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017774.step2.timeout-reversal.json`
  - **TC-017775** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017775.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017775.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017775.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017775.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017775.step4.timeout-reversal.json`
  - **TC-017776** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017776.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017776.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017776.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017776.step3.totals.json`
  - **TC-017777** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017777.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017777.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017777.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017777.step3.totals.json`
  - **TC-017778** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017778.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017778.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017778.step2.totals.json`
  - **TC-017782** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017782.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017784** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017784.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017785** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017785.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017786** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe — TC-017786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017786.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017818** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017818.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017819** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017819.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017821** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017821.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017822** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017822.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017823** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017823.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017825** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017825.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017826** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017826.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017830** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017830.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017831** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017831.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017832** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017832.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017833** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017833.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017834** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017834.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017834.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017834.step2.reversal.json`
  - **TC-017835** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017835.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017835.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017835.step2.timeout-reversal.json`
  - **TC-017836** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017836.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017836.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017836.step2.void.json`
  - **TC-017837** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017837.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017837.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017837.step2.timeout-reversal.json`
  - **TC-017838** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017838.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017838.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017838.step2.split-tender.json`
  - **TC-017839** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017839.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017839.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017839.step2.timeout-reversal.json`
  - **TC-017840** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017840.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017840.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017840.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017840.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017840.step4.timeout-reversal.json`
  - **TC-017841** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017841.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017841.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017841.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017841.step3.totals.json`
  - **TC-017842** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017842.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017842.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017842.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017842.step3.totals.json`
  - **TC-017843** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017843.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017843.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017843.step2.totals.json`
  - **TC-017846** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017846.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017847** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017847.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017849** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed — TC-017849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017849.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018041** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-018041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018041.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018042** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-018042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018042.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018043** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-018043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018043.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018043.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018043.step2.void-return.json`
  - **TC-018044** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-018044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018044.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018044.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018044.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018044.step3.totals.json`
  - **TC-018045** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-018045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018045.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018045.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018045.step2.totals.json`
  - **TC-018046** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-018046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018046.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018059** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-018059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018059.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018060** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-018060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018060.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018061** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-018061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018061.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018061.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018061.step2.void-return.json`
  - **TC-018062** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-018062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018062.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018062.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018062.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018062.step3.totals.json`
  - **TC-018063** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-018063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018063.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018063.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018063.step2.totals.json`
  - **TC-018064** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-018064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018064.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018021** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018021.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018022** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018022.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018023** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018023.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018023.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018023.step2.void-return.json`
  - **TC-018024** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018024.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018024.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018024.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018024.step3.totals.json`
  - **TC-018025** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018025.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018025.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018025.step2.totals.json`
  - **TC-018026** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018026.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018088** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018088.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-018089** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018089.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-018092** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip — TC-018092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018092.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018028** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip — TC-018028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018028.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018029** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip — TC-018029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018029.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018030** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip — TC-018030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018030.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018030.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018030.step2.void-return.json`
  - **TC-018031** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip — TC-018031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018031.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018031.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018031.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018031.step3.totals.json`
  - **TC-018032** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip — TC-018032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018032.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018032.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018032.step2.totals.json`
  - **TC-018033** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip — TC-018033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018033.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018053** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback — TC-018053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018053.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018054** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback — TC-018054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018054.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018055** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback — TC-018055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018055.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018055.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018055.step2.void-return.json`
  - **TC-018056** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback — TC-018056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018056.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018056.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018056.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018056.step3.totals.json`
  - **TC-018057** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback — TC-018057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018057.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018057.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018057.step2.totals.json`
  - **TC-018058** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback — TC-018058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018058.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018035** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe — TC-018035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018035.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018036** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe — TC-018036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018036.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018037** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe — TC-018037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018037.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018037.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018037.step2.void-return.json`
  - **TC-018038** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe — TC-018038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018038.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018038.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018038.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018038.step3.totals.json`
  - **TC-018039** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe — TC-018039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018039.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018039.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018039.step2.totals.json`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018047** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed — TC-018047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018047.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018048** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed — TC-018048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018048.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018049** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed — TC-018049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018049.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018049.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018049.step2.void-return.json`
  - **TC-018050** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed — TC-018050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018050.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018050.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018050.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018050.step3.totals.json`
  - **TC-018051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed — TC-018051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018051.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018051.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018051.step2.totals.json`
  - **TC-018052** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed — TC-018052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018052.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC PayPoint Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

_No orphaned or unresolved links._
## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
