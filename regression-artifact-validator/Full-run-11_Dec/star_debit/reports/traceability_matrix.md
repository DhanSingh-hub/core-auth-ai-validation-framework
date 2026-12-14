# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-a425d7cab1` · Filter `full-atl105` · Selection `{"network": ["STAR"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:19:26.295436+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:19:29.324652+00:00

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
| Total scenarios / test cases | 175 / 407 |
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
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004988 |  | PASS | test_data/TD-TC-004988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004989 |  | PASS | test_data/TD-TC-004989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004990 |  | PASS | test_data/TD-TC-004990.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004991 |  | PASS | test_data/TD-TC-004991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004992 |  | PASS | step 1: test_data/TD-TC-004992.step1.auth-only.json; step 2: test_data/TD-TC-004992.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004993 |  | PASS | step 1: test_data/TD-TC-004993.step1.auth-only.json; step 2: test_data/TD-TC-004993.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004994 |  | PASS | step 1: test_data/TD-TC-004994.step1.auth-only.json; step 2: test_data/TD-TC-004994.step2.completion.json; step 3: test_data/TD-TC-004994.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004995 |  | PASS | step 1: test_data/TD-TC-004995.step1.auth-only.json; step 2: test_data/TD-TC-004995.step2.completion.json; step 3: test_data/TD-TC-004995.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004996 |  | PASS | step 1: test_data/TD-TC-004996.step1.auth-only.json; step 2: test_data/TD-TC-004996.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004997 |  | PASS | step 1: test_data/TD-TC-004997.step1.auth-only.json; step 2: test_data/TD-TC-004997.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004998 |  | PASS | step 1: test_data/TD-TC-004998.step1.auth-only.json; step 2: test_data/TD-TC-004998.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004999 |  | PASS | step 1: test_data/TD-TC-004999.step1.auth-only.json; step 2: test_data/TD-TC-004999.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005000 |  | PASS | step 1: test_data/TD-TC-005000.step1.auth-only.json; step 2: test_data/TD-TC-005000.step2.cancellation.json; step 3: test_data/TD-TC-005000.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005001 |  | PASS | step 1: test_data/TD-TC-005001.step1.auth-only.json; step 2: test_data/TD-TC-005001.step2.cancellation.json; step 3: test_data/TD-TC-005001.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005002 |  | PASS | step 1: test_data/TD-TC-005002.step1.auth-only.json; step 2: test_data/TD-TC-005002.step2.completion.json; step 3: test_data/TD-TC-005002.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005003 |  | PASS | step 1: test_data/TD-TC-005003.step1.auth-only.json; step 2: test_data/TD-TC-005003.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005004 |  | PASS | step 1: test_data/TD-TC-005004.step1.auth-only.json; step 2: test_data/TD-TC-005004.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005005 |  | PASS | test_data/TD-TC-005005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005024 |  | PASS | test_data/TD-TC-005024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005025 |  | PASS | test_data/TD-TC-005025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005026 |  | PASS | test_data/TD-TC-005026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005027 |  | PASS | test_data/TD-TC-005027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005028 |  | PASS | step 1: test_data/TD-TC-005028.step1.auth-only.json; step 2: test_data/TD-TC-005028.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005029 |  | PASS | step 1: test_data/TD-TC-005029.step1.auth-only.json; step 2: test_data/TD-TC-005029.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005030 |  | PASS | step 1: test_data/TD-TC-005030.step1.auth-only.json; step 2: test_data/TD-TC-005030.step2.completion.json; step 3: test_data/TD-TC-005030.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005031 |  | PASS | step 1: test_data/TD-TC-005031.step1.auth-only.json; step 2: test_data/TD-TC-005031.step2.completion.json; step 3: test_data/TD-TC-005031.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005032 |  | PASS | step 1: test_data/TD-TC-005032.step1.auth-only.json; step 2: test_data/TD-TC-005032.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005033 |  | PASS | step 1: test_data/TD-TC-005033.step1.auth-only.json; step 2: test_data/TD-TC-005033.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005034 |  | PASS | step 1: test_data/TD-TC-005034.step1.auth-only.json; step 2: test_data/TD-TC-005034.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005035 |  | PASS | step 1: test_data/TD-TC-005035.step1.auth-only.json; step 2: test_data/TD-TC-005035.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005036 |  | PASS | step 1: test_data/TD-TC-005036.step1.auth-only.json; step 2: test_data/TD-TC-005036.step2.cancellation.json; step 3: test_data/TD-TC-005036.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005037 |  | PASS | step 1: test_data/TD-TC-005037.step1.auth-only.json; step 2: test_data/TD-TC-005037.step2.cancellation.json; step 3: test_data/TD-TC-005037.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005038 |  | PASS | step 1: test_data/TD-TC-005038.step1.auth-only.json; step 2: test_data/TD-TC-005038.step2.completion.json; step 3: test_data/TD-TC-005038.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005039 |  | PASS | step 1: test_data/TD-TC-005039.step1.auth-only.json; step 2: test_data/TD-TC-005039.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005040 |  | PASS | step 1: test_data/TD-TC-005040.step1.auth-only.json; step 2: test_data/TD-TC-005040.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005041 |  | PASS | test_data/TD-TC-005041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004927 |  | PASS | test_data/TD-TC-004927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004928 |  | PASS | test_data/TD-TC-004928.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004929 |  | PASS | test_data/TD-TC-004929.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004930 |  | PASS | test_data/TD-TC-004930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004931 |  | PASS | step 1: test_data/TD-TC-004931.step1.auth-only.json; step 2: test_data/TD-TC-004931.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004932 |  | PASS | step 1: test_data/TD-TC-004932.step1.auth-only.json; step 2: test_data/TD-TC-004932.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004933 |  | PASS | step 1: test_data/TD-TC-004933.step1.auth-only.json; step 2: test_data/TD-TC-004933.step2.completion.json; step 3: test_data/TD-TC-004933.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004934 |  | PASS | step 1: test_data/TD-TC-004934.step1.auth-only.json; step 2: test_data/TD-TC-004934.step2.completion.json; step 3: test_data/TD-TC-004934.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004935 |  | PASS | step 1: test_data/TD-TC-004935.step1.auth-only.json; step 2: test_data/TD-TC-004935.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004936 |  | PASS | step 1: test_data/TD-TC-004936.step1.auth-only.json; step 2: test_data/TD-TC-004936.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004937 |  | PASS | step 1: test_data/TD-TC-004937.step1.auth-only.json; step 2: test_data/TD-TC-004937.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004938 |  | PASS | step 1: test_data/TD-TC-004938.step1.auth-only.json; step 2: test_data/TD-TC-004938.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004939 |  | PASS | step 1: test_data/TD-TC-004939.step1.auth-only.json; step 2: test_data/TD-TC-004939.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004940 |  | PASS | step 1: test_data/TD-TC-004940.step1.auth-only.json; step 2: test_data/TD-TC-004940.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004941 |  | PASS | step 1: test_data/TD-TC-004941.step1.auth-only.json; step 2: test_data/TD-TC-004941.step2.cancellation.json; step 3: test_data/TD-TC-004941.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004942 |  | PASS | step 1: test_data/TD-TC-004942.step1.auth-only.json; step 2: test_data/TD-TC-004942.step2.cancellation.json; step 3: test_data/TD-TC-004942.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004943 |  | PASS | step 1: test_data/TD-TC-004943.step1.auth-only.json; step 2: test_data/TD-TC-004943.step2.completion.json; step 3: test_data/TD-TC-004943.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004944 |  | PASS | step 1: test_data/TD-TC-004944.step1.auth-only.json; step 2: test_data/TD-TC-004944.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004945 |  | PASS | test_data/TD-TC-004945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004946 |  | PASS | step 1: test_data/TD-TC-004946.step1.auth-only.json; step 2: test_data/TD-TC-004946.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004948 |  | PASS | test_data/TD-TC-004948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005128 |  | PASS | test_data/TD-TC-005128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004949 |  | PASS | test_data/TD-TC-004949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004950 |  | PASS | test_data/TD-TC-004950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004951 |  | PASS | test_data/TD-TC-004951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004952 |  | PASS | test_data/TD-TC-004952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004953 |  | PASS | step 1: test_data/TD-TC-004953.step1.auth-only.json; step 2: test_data/TD-TC-004953.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004954 |  | PASS | step 1: test_data/TD-TC-004954.step1.auth-only.json; step 2: test_data/TD-TC-004954.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004955 |  | PASS | step 1: test_data/TD-TC-004955.step1.auth-only.json; step 2: test_data/TD-TC-004955.step2.completion.json; step 3: test_data/TD-TC-004955.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004956 |  | PASS | step 1: test_data/TD-TC-004956.step1.auth-only.json; step 2: test_data/TD-TC-004956.step2.completion.json; step 3: test_data/TD-TC-004956.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004957 |  | PASS | step 1: test_data/TD-TC-004957.step1.auth-only.json; step 2: test_data/TD-TC-004957.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004958 |  | PASS | step 1: test_data/TD-TC-004958.step1.auth-only.json; step 2: test_data/TD-TC-004958.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004959 |  | PASS | step 1: test_data/TD-TC-004959.step1.auth-only.json; step 2: test_data/TD-TC-004959.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004960 |  | PASS | step 1: test_data/TD-TC-004960.step1.auth-only.json; step 2: test_data/TD-TC-004960.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004961 |  | PASS | step 1: test_data/TD-TC-004961.step1.auth-only.json; step 2: test_data/TD-TC-004961.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004962 |  | PASS | step 1: test_data/TD-TC-004962.step1.auth-only.json; step 2: test_data/TD-TC-004962.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004963 |  | PASS | step 1: test_data/TD-TC-004963.step1.auth-only.json; step 2: test_data/TD-TC-004963.step2.cancellation.json; step 3: test_data/TD-TC-004963.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004964 |  | PASS | step 1: test_data/TD-TC-004964.step1.auth-only.json; step 2: test_data/TD-TC-004964.step2.cancellation.json; step 3: test_data/TD-TC-004964.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004965 |  | PASS | step 1: test_data/TD-TC-004965.step1.auth-only.json; step 2: test_data/TD-TC-004965.step2.completion.json; step 3: test_data/TD-TC-004965.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004966 |  | PASS | step 1: test_data/TD-TC-004966.step1.auth-only.json; step 2: test_data/TD-TC-004966.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004967 |  | PASS | test_data/TD-TC-004967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004968 |  | PASS | step 1: test_data/TD-TC-004968.step1.auth-only.json; step 2: test_data/TD-TC-004968.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005120 |  | PASS | test_data/TD-TC-005120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005126 |  | PASS | test_data/TD-TC-005126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005006 |  | PASS | test_data/TD-TC-005006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005007 |  | PASS | test_data/TD-TC-005007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005008 |  | PASS | test_data/TD-TC-005008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005009 |  | PASS | test_data/TD-TC-005009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005010 |  | PASS | step 1: test_data/TD-TC-005010.step1.auth-only.json; step 2: test_data/TD-TC-005010.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005011 |  | PASS | step 1: test_data/TD-TC-005011.step1.auth-only.json; step 2: test_data/TD-TC-005011.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005012 |  | PASS | step 1: test_data/TD-TC-005012.step1.auth-only.json; step 2: test_data/TD-TC-005012.step2.completion.json; step 3: test_data/TD-TC-005012.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005013 |  | PASS | step 1: test_data/TD-TC-005013.step1.auth-only.json; step 2: test_data/TD-TC-005013.step2.completion.json; step 3: test_data/TD-TC-005013.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005014 |  | PASS | step 1: test_data/TD-TC-005014.step1.auth-only.json; step 2: test_data/TD-TC-005014.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005015 |  | PASS | step 1: test_data/TD-TC-005015.step1.auth-only.json; step 2: test_data/TD-TC-005015.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005016 |  | PASS | step 1: test_data/TD-TC-005016.step1.auth-only.json; step 2: test_data/TD-TC-005016.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005017 |  | PASS | step 1: test_data/TD-TC-005017.step1.auth-only.json; step 2: test_data/TD-TC-005017.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005018 |  | PASS | step 1: test_data/TD-TC-005018.step1.auth-only.json; step 2: test_data/TD-TC-005018.step2.cancellation.json; step 3: test_data/TD-TC-005018.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005019 |  | PASS | step 1: test_data/TD-TC-005019.step1.auth-only.json; step 2: test_data/TD-TC-005019.step2.cancellation.json; step 3: test_data/TD-TC-005019.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005020 |  | PASS | step 1: test_data/TD-TC-005020.step1.auth-only.json; step 2: test_data/TD-TC-005020.step2.completion.json; step 3: test_data/TD-TC-005020.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005021 |  | PASS | step 1: test_data/TD-TC-005021.step1.auth-only.json; step 2: test_data/TD-TC-005021.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005022 |  | PASS | step 1: test_data/TD-TC-005022.step1.auth-only.json; step 2: test_data/TD-TC-005022.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005023 |  | PASS | test_data/TD-TC-005023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004970 |  | PASS | test_data/TD-TC-004970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004971 |  | PASS | test_data/TD-TC-004971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004972 |  | PASS | test_data/TD-TC-004972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004973 |  | PASS | test_data/TD-TC-004973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004974 |  | PASS | step 1: test_data/TD-TC-004974.step1.auth-only.json; step 2: test_data/TD-TC-004974.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004975 |  | PASS | step 1: test_data/TD-TC-004975.step1.auth-only.json; step 2: test_data/TD-TC-004975.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004976 |  | PASS | step 1: test_data/TD-TC-004976.step1.auth-only.json; step 2: test_data/TD-TC-004976.step2.completion.json; step 3: test_data/TD-TC-004976.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004977 |  | PASS | step 1: test_data/TD-TC-004977.step1.auth-only.json; step 2: test_data/TD-TC-004977.step2.completion.json; step 3: test_data/TD-TC-004977.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004978 |  | PASS | step 1: test_data/TD-TC-004978.step1.auth-only.json; step 2: test_data/TD-TC-004978.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004979 |  | PASS | step 1: test_data/TD-TC-004979.step1.auth-only.json; step 2: test_data/TD-TC-004979.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004980 |  | PASS | step 1: test_data/TD-TC-004980.step1.auth-only.json; step 2: test_data/TD-TC-004980.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004981 |  | PASS | step 1: test_data/TD-TC-004981.step1.auth-only.json; step 2: test_data/TD-TC-004981.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004982 |  | PASS | step 1: test_data/TD-TC-004982.step1.auth-only.json; step 2: test_data/TD-TC-004982.step2.cancellation.json; step 3: test_data/TD-TC-004982.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004983 |  | PASS | step 1: test_data/TD-TC-004983.step1.auth-only.json; step 2: test_data/TD-TC-004983.step2.cancellation.json; step 3: test_data/TD-TC-004983.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004984 |  | PASS | step 1: test_data/TD-TC-004984.step1.auth-only.json; step 2: test_data/TD-TC-004984.step2.completion.json; step 3: test_data/TD-TC-004984.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004985 |  | PASS | step 1: test_data/TD-TC-004985.step1.auth-only.json; step 2: test_data/TD-TC-004985.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004986 |  | PASS | step 1: test_data/TD-TC-004986.step1.auth-only.json; step 2: test_data/TD-TC-004986.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005105 |  | PASS | test_data/TD-TC-005105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005106 |  | PASS | test_data/TD-TC-005106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005107 |  | PASS | test_data/TD-TC-005107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005108 |  | PASS | step 1: test_data/TD-TC-005108.step1.balance-inquiry.json; step 2: test_data/TD-TC-005108.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005109 |  | PASS | test_data/TD-TC-005109.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-005115 |  | PASS | test_data/TD-TC-005115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-005116 |  | PASS | test_data/TD-TC-005116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-005117 |  | PASS | test_data/TD-TC-005117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-005118 |  | PASS | step 1: test_data/TD-TC-005118.step1.balance-inquiry.json; step 2: test_data/TD-TC-005118.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-005119 |  | PASS | test_data/TD-TC-005119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005087 |  | PASS | test_data/TD-TC-005087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005088 |  | PASS | test_data/TD-TC-005088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005089 |  | PASS | test_data/TD-TC-005089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005090 |  | PASS | step 1: test_data/TD-TC-005090.step1.balance-inquiry.json; step 2: test_data/TD-TC-005090.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005091 |  | PASS | test_data/TD-TC-005091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005093 |  | PASS | test_data/TD-TC-005093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005121 |  | PASS | test_data/TD-TC-005121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-005124 |  | PASS | test_data/TD-TC-005124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-005094 |  | PASS | test_data/TD-TC-005094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-005095 |  | PASS | test_data/TD-TC-005095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-005096 |  | PASS | test_data/TD-TC-005096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-005097 |  | PASS | step 1: test_data/TD-TC-005097.step1.balance-inquiry.json; step 2: test_data/TD-TC-005097.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-005098 |  | PASS | test_data/TD-TC-005098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-005127 |  | PASS | test_data/TD-TC-005127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-005110 |  | PASS | test_data/TD-TC-005110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-005111 |  | PASS | test_data/TD-TC-005111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-005112 |  | PASS | test_data/TD-TC-005112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-005113 |  | PASS | step 1: test_data/TD-TC-005113.step1.balance-inquiry.json; step 2: test_data/TD-TC-005113.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-005114 |  | PASS | test_data/TD-TC-005114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-005100 |  | PASS | test_data/TD-TC-005100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-005101 |  | PASS | test_data/TD-TC-005101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-005102 |  | PASS | test_data/TD-TC-005102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-005103 |  | PASS | step 1: test_data/TD-TC-005103.step1.balance-inquiry.json; step 2: test_data/TD-TC-005103.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004766 |  | PASS | test_data/TD-TC-004766.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004767 |  | PASS | test_data/TD-TC-004767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004768 |  | PASS | test_data/TD-TC-004768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004770 |  | PASS | test_data/TD-TC-004770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004771 |  | PASS | test_data/TD-TC-004771.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004772 |  | PASS | test_data/TD-TC-004772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004773 |  | PASS | test_data/TD-TC-004773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004774 |  | PASS | test_data/TD-TC-004774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004776 |  | PASS | test_data/TD-TC-004776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004777 |  | PASS | test_data/TD-TC-004777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004784 |  | PASS | test_data/TD-TC-004784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004785 |  | PASS | test_data/TD-TC-004785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004786 |  | PASS | test_data/TD-TC-004786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004787 |  | PASS | test_data/TD-TC-004787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004788 |  | PASS | step 1: test_data/TD-TC-004788.step1.purchase.json; step 2: test_data/TD-TC-004788.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004789 |  | PASS | step 1: test_data/TD-TC-004789.step1.purchase.json; step 2: test_data/TD-TC-004789.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004790 |  | PASS | step 1: test_data/TD-TC-004790.step1.purchase.json; step 2: test_data/TD-TC-004790.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004791 |  | PASS | step 1: test_data/TD-TC-004791.step1.purchase.json; step 2: test_data/TD-TC-004791.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004792 |  | PASS | step 1: test_data/TD-TC-004792.step1.purchase.json; step 2: test_data/TD-TC-004792.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004793 |  | PASS | step 1: test_data/TD-TC-004793.step1.purchase.json; step 2: test_data/TD-TC-004793.step2.timeout-reversal.json; step 3: test_data/TD-TC-004793.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004794 |  | PASS | step 1: test_data/TD-TC-004794.step1.purchase.json; step 2: test_data/TD-TC-004794.step2.timeout-reversal.json; step 3: test_data/TD-TC-004794.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004795 |  | PASS | step 1: test_data/TD-TC-004795.step1.purchase.json; step 2: test_data/TD-TC-004795.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004796 |  | PASS | step 1: test_data/TD-TC-004796.step1.purchase.json; step 2: test_data/TD-TC-004796.step2.timeout-reversal.json; step 3: test_data/TD-TC-004796.step3.timeout-reversal.json; step 4: test_data/TD-TC-004796.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004797 |  | PASS | step 1: test_data/TD-TC-004797.step1.purchase.json; step 2: test_data/TD-TC-004797.step2.reversal.json; step 3: test_data/TD-TC-004797.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004798 |  | PASS | step 1: test_data/TD-TC-004798.step1.purchase.json; step 2: test_data/TD-TC-004798.step2.timeout-reversal.json; step 3: test_data/TD-TC-004798.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004799 |  | PASS | step 1: test_data/TD-TC-004799.step1.purchase.json; step 2: test_data/TD-TC-004799.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004801 |  | PASS | test_data/TD-TC-004801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004802 |  | PASS | test_data/TD-TC-004802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004804 |  | PASS | test_data/TD-TC-004804.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004805 |  | PASS | test_data/TD-TC-004805.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004886 |  | PASS | test_data/TD-TC-004886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004887 |  | PASS | test_data/TD-TC-004887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004888 |  | PASS | test_data/TD-TC-004888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004890 |  | PASS | test_data/TD-TC-004890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004891 |  | PASS | test_data/TD-TC-004891.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004892 |  | PASS | test_data/TD-TC-004892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004893 |  | PASS | test_data/TD-TC-004893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004894 |  | PASS | test_data/TD-TC-004894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004896 |  | PASS | test_data/TD-TC-004896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004897 |  | PASS | test_data/TD-TC-004897.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004904 |  | PASS | test_data/TD-TC-004904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004905 |  | PASS | test_data/TD-TC-004905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004906 |  | PASS | test_data/TD-TC-004906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004907 |  | PASS | test_data/TD-TC-004907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004908 |  | PASS | test_data/TD-TC-004908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004909 |  | PASS | step 1: test_data/TD-TC-004909.step1.purchase.json; step 2: test_data/TD-TC-004909.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004910 |  | PASS | step 1: test_data/TD-TC-004910.step1.purchase.json; step 2: test_data/TD-TC-004910.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004911 |  | PASS | step 1: test_data/TD-TC-004911.step1.purchase.json; step 2: test_data/TD-TC-004911.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004912 |  | PASS | step 1: test_data/TD-TC-004912.step1.purchase.json; step 2: test_data/TD-TC-004912.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004913 |  | PASS | step 1: test_data/TD-TC-004913.step1.purchase.json; step 2: test_data/TD-TC-004913.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004914 |  | PASS | step 1: test_data/TD-TC-004914.step1.purchase.json; step 2: test_data/TD-TC-004914.step2.timeout-reversal.json; step 3: test_data/TD-TC-004914.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004915 |  | PASS | step 1: test_data/TD-TC-004915.step1.purchase.json; step 2: test_data/TD-TC-004915.step2.timeout-reversal.json; step 3: test_data/TD-TC-004915.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004916 |  | PASS | step 1: test_data/TD-TC-004916.step1.purchase.json; step 2: test_data/TD-TC-004916.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004917 |  | PASS | step 1: test_data/TD-TC-004917.step1.purchase.json; step 2: test_data/TD-TC-004917.step2.timeout-reversal.json; step 3: test_data/TD-TC-004917.step3.timeout-reversal.json; step 4: test_data/TD-TC-004917.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004918 |  | PASS | step 1: test_data/TD-TC-004918.step1.purchase.json; step 2: test_data/TD-TC-004918.step2.reversal.json; step 3: test_data/TD-TC-004918.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004919 |  | PASS | step 1: test_data/TD-TC-004919.step1.purchase.json; step 2: test_data/TD-TC-004919.step2.timeout-reversal.json; step 3: test_data/TD-TC-004919.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004920 |  | PASS | step 1: test_data/TD-TC-004920.step1.purchase.json; step 2: test_data/TD-TC-004920.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004922 |  | PASS | test_data/TD-TC-004922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004923 |  | PASS | test_data/TD-TC-004923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004925 |  | PASS | test_data/TD-TC-004925.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004926 |  | PASS | test_data/TD-TC-004926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004846 |  | PASS | test_data/TD-TC-004846.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004847 |  | PASS | test_data/TD-TC-004847.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004848 |  | PASS | test_data/TD-TC-004848.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004850 |  | PASS | test_data/TD-TC-004850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004851 |  | PASS | test_data/TD-TC-004851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004852 |  | PASS | test_data/TD-TC-004852.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004853 |  | PASS | test_data/TD-TC-004853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004854 |  | PASS | test_data/TD-TC-004854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004856 |  | PASS | test_data/TD-TC-004856.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004857 |  | PASS | test_data/TD-TC-004857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004864 |  | PASS | test_data/TD-TC-004864.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004865 |  | PASS | test_data/TD-TC-004865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004866 |  | PASS | test_data/TD-TC-004866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004867 |  | PASS | test_data/TD-TC-004867.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004868 |  | PASS | step 1: test_data/TD-TC-004868.step1.purchase.json; step 2: test_data/TD-TC-004868.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004869 |  | PASS | step 1: test_data/TD-TC-004869.step1.purchase.json; step 2: test_data/TD-TC-004869.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004870 |  | PASS | step 1: test_data/TD-TC-004870.step1.purchase.json; step 2: test_data/TD-TC-004870.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004871 |  | PASS | step 1: test_data/TD-TC-004871.step1.purchase.json; step 2: test_data/TD-TC-004871.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004872 |  | PASS | step 1: test_data/TD-TC-004872.step1.purchase.json; step 2: test_data/TD-TC-004872.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004873 |  | PASS | step 1: test_data/TD-TC-004873.step1.purchase.json; step 2: test_data/TD-TC-004873.step2.timeout-reversal.json; step 3: test_data/TD-TC-004873.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004874 |  | PASS | step 1: test_data/TD-TC-004874.step1.purchase.json; step 2: test_data/TD-TC-004874.step2.timeout-reversal.json; step 3: test_data/TD-TC-004874.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004875 |  | PASS | step 1: test_data/TD-TC-004875.step1.purchase.json; step 2: test_data/TD-TC-004875.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004876 |  | PASS | step 1: test_data/TD-TC-004876.step1.purchase.json; step 2: test_data/TD-TC-004876.step2.timeout-reversal.json; step 3: test_data/TD-TC-004876.step3.timeout-reversal.json; step 4: test_data/TD-TC-004876.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004877 |  | PASS | step 1: test_data/TD-TC-004877.step1.purchase.json; step 2: test_data/TD-TC-004877.step2.reversal.json; step 3: test_data/TD-TC-004877.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004878 |  | PASS | step 1: test_data/TD-TC-004878.step1.purchase.json; step 2: test_data/TD-TC-004878.step2.timeout-reversal.json; step 3: test_data/TD-TC-004878.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004879 |  | PASS | step 1: test_data/TD-TC-004879.step1.purchase.json; step 2: test_data/TD-TC-004879.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004882 |  | PASS | test_data/TD-TC-004882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004884 |  | PASS | test_data/TD-TC-004884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-004885 |  | PASS | test_data/TD-TC-004885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004637 |  | PASS | test_data/TD-TC-004637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004638 |  | PASS | test_data/TD-TC-004638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004639 |  | PASS | test_data/TD-TC-004639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004641 |  | PASS | test_data/TD-TC-004641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004642 |  | PASS | test_data/TD-TC-004642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004643 |  | PASS | test_data/TD-TC-004643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004644 |  | PASS | test_data/TD-TC-004644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004645 |  | PASS | test_data/TD-TC-004645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004647 |  | PASS | test_data/TD-TC-004647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004648 |  | PASS | test_data/TD-TC-004648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004655 |  | PASS | test_data/TD-TC-004655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004656 |  | PASS | test_data/TD-TC-004656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004657 |  | PASS | test_data/TD-TC-004657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004658 |  | PASS | test_data/TD-TC-004658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004659 |  | PASS | test_data/TD-TC-004659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004661 |  | PASS | test_data/TD-TC-004661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004662 |  | PASS | test_data/TD-TC-004662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004663 |  | PASS | test_data/TD-TC-004663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004664 |  | PASS | step 1: test_data/TD-TC-004664.step1.purchase.json; step 2: test_data/TD-TC-004664.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004665 |  | PASS | step 1: test_data/TD-TC-004665.step1.purchase.json; step 2: test_data/TD-TC-004665.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004666 |  | PASS | step 1: test_data/TD-TC-004666.step1.purchase.json; step 2: test_data/TD-TC-004666.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004667 |  | PASS | step 1: test_data/TD-TC-004667.step1.purchase.json; step 2: test_data/TD-TC-004667.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004668 |  | PASS | step 1: test_data/TD-TC-004668.step1.purchase.json; step 2: test_data/TD-TC-004668.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004669 |  | PASS | step 1: test_data/TD-TC-004669.step1.purchase.json; step 2: test_data/TD-TC-004669.step2.timeout-reversal.json; step 3: test_data/TD-TC-004669.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004670 |  | PASS | step 1: test_data/TD-TC-004670.step1.purchase.json; step 2: test_data/TD-TC-004670.step2.timeout-reversal.json; step 3: test_data/TD-TC-004670.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004671 |  | PASS | step 1: test_data/TD-TC-004671.step1.purchase.json; step 2: test_data/TD-TC-004671.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004672 |  | PASS | step 1: test_data/TD-TC-004672.step1.purchase.json; step 2: test_data/TD-TC-004672.step2.timeout-reversal.json; step 3: test_data/TD-TC-004672.step3.timeout-reversal.json; step 4: test_data/TD-TC-004672.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004673 |  | PASS | step 1: test_data/TD-TC-004673.step1.purchase.json; step 2: test_data/TD-TC-004673.step2.reversal.json; step 3: test_data/TD-TC-004673.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004674 |  | PASS | step 1: test_data/TD-TC-004674.step1.purchase.json; step 2: test_data/TD-TC-004674.step2.timeout-reversal.json; step 3: test_data/TD-TC-004674.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004675 |  | PASS | step 1: test_data/TD-TC-004675.step1.purchase.json; step 2: test_data/TD-TC-004675.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004678 |  | PASS | test_data/TD-TC-004678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004680 |  | PASS | test_data/TD-TC-004680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004681 |  | PASS | test_data/TD-TC-004681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004682 |  | PASS | test_data/TD-TC-004682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004683 |  | PASS | test_data/TD-TC-004683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004684 |  | PASS | test_data/TD-TC-004684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005125 |  | PASS | test_data/TD-TC-005125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004685 |  | PASS | test_data/TD-TC-004685.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004686 |  | PASS | test_data/TD-TC-004686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004687 |  | PASS | test_data/TD-TC-004687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004689 |  | PASS | test_data/TD-TC-004689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004690 |  | PASS | test_data/TD-TC-004690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004691 |  | PASS | test_data/TD-TC-004691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004692 |  | PASS | test_data/TD-TC-004692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004693 |  | PASS | test_data/TD-TC-004693.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004695 |  | PASS | test_data/TD-TC-004695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004696 |  | PASS | test_data/TD-TC-004696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004703 |  | PASS | test_data/TD-TC-004703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004704 |  | PASS | test_data/TD-TC-004704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004705 |  | PASS | test_data/TD-TC-004705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004707 |  | PASS | test_data/TD-TC-004707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004708 |  | PASS | step 1: test_data/TD-TC-004708.step1.purchase.json; step 2: test_data/TD-TC-004708.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004709 |  | PASS | step 1: test_data/TD-TC-004709.step1.purchase.json; step 2: test_data/TD-TC-004709.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004710 |  | PASS | step 1: test_data/TD-TC-004710.step1.purchase.json; step 2: test_data/TD-TC-004710.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004711 |  | PASS | step 1: test_data/TD-TC-004711.step1.purchase.json; step 2: test_data/TD-TC-004711.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004712 |  | PASS | step 1: test_data/TD-TC-004712.step1.purchase.json; step 2: test_data/TD-TC-004712.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004713 |  | PASS | step 1: test_data/TD-TC-004713.step1.purchase.json; step 2: test_data/TD-TC-004713.step2.timeout-reversal.json; step 3: test_data/TD-TC-004713.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004714 |  | PASS | step 1: test_data/TD-TC-004714.step1.purchase.json; step 2: test_data/TD-TC-004714.step2.timeout-reversal.json; step 3: test_data/TD-TC-004714.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004715 |  | PASS | step 1: test_data/TD-TC-004715.step1.purchase.json; step 2: test_data/TD-TC-004715.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004716 |  | PASS | step 1: test_data/TD-TC-004716.step1.purchase.json; step 2: test_data/TD-TC-004716.step2.timeout-reversal.json; step 3: test_data/TD-TC-004716.step3.timeout-reversal.json; step 4: test_data/TD-TC-004716.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004717 |  | PASS | step 1: test_data/TD-TC-004717.step1.purchase.json; step 2: test_data/TD-TC-004717.step2.reversal.json; step 3: test_data/TD-TC-004717.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004718 |  | PASS | step 1: test_data/TD-TC-004718.step1.purchase.json; step 2: test_data/TD-TC-004718.step2.timeout-reversal.json; step 3: test_data/TD-TC-004718.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004719 |  | PASS | step 1: test_data/TD-TC-004719.step1.purchase.json; step 2: test_data/TD-TC-004719.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004722 |  | PASS | test_data/TD-TC-004722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004724 |  | PASS | test_data/TD-TC-004724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004725 |  | PASS | test_data/TD-TC-004725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004806 |  | PASS | test_data/TD-TC-004806.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004807 |  | PASS | test_data/TD-TC-004807.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004808 |  | PASS | test_data/TD-TC-004808.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004810 |  | PASS | test_data/TD-TC-004810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004811 |  | PASS | test_data/TD-TC-004811.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004812 |  | PASS | test_data/TD-TC-004812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004813 |  | PASS | test_data/TD-TC-004813.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004814 |  | PASS | test_data/TD-TC-004814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004816 |  | PASS | test_data/TD-TC-004816.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004817 |  | PASS | test_data/TD-TC-004817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004824 |  | PASS | test_data/TD-TC-004824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004825 |  | PASS | test_data/TD-TC-004825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004826 |  | PASS | test_data/TD-TC-004826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004827 |  | PASS | test_data/TD-TC-004827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004828 |  | PASS | step 1: test_data/TD-TC-004828.step1.purchase.json; step 2: test_data/TD-TC-004828.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004829 |  | PASS | step 1: test_data/TD-TC-004829.step1.purchase.json; step 2: test_data/TD-TC-004829.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004830 |  | PASS | step 1: test_data/TD-TC-004830.step1.purchase.json; step 2: test_data/TD-TC-004830.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004831 |  | PASS | step 1: test_data/TD-TC-004831.step1.purchase.json; step 2: test_data/TD-TC-004831.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004832 |  | PASS | step 1: test_data/TD-TC-004832.step1.purchase.json; step 2: test_data/TD-TC-004832.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004833 |  | PASS | step 1: test_data/TD-TC-004833.step1.purchase.json; step 2: test_data/TD-TC-004833.step2.timeout-reversal.json; step 3: test_data/TD-TC-004833.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004834 |  | PASS | step 1: test_data/TD-TC-004834.step1.purchase.json; step 2: test_data/TD-TC-004834.step2.timeout-reversal.json; step 3: test_data/TD-TC-004834.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004835 |  | PASS | step 1: test_data/TD-TC-004835.step1.purchase.json; step 2: test_data/TD-TC-004835.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004836 |  | PASS | step 1: test_data/TD-TC-004836.step1.purchase.json; step 2: test_data/TD-TC-004836.step2.timeout-reversal.json; step 3: test_data/TD-TC-004836.step3.timeout-reversal.json; step 4: test_data/TD-TC-004836.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004837 |  | PASS | step 1: test_data/TD-TC-004837.step1.purchase.json; step 2: test_data/TD-TC-004837.step2.reversal.json; step 3: test_data/TD-TC-004837.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004838 |  | PASS | step 1: test_data/TD-TC-004838.step1.purchase.json; step 2: test_data/TD-TC-004838.step2.timeout-reversal.json; step 3: test_data/TD-TC-004838.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004839 |  | PASS | step 1: test_data/TD-TC-004839.step1.purchase.json; step 2: test_data/TD-TC-004839.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004841 |  | PASS | test_data/TD-TC-004841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004842 |  | PASS | test_data/TD-TC-004842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004844 |  | PASS | test_data/TD-TC-004844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004845 |  | PASS | test_data/TD-TC-004845.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004726 |  | PASS | test_data/TD-TC-004726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004727 |  | PASS | test_data/TD-TC-004727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004728 |  | PASS | test_data/TD-TC-004728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004730 |  | PASS | test_data/TD-TC-004730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004731 |  | PASS | test_data/TD-TC-004731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004732 |  | PASS | test_data/TD-TC-004732.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004733 |  | PASS | test_data/TD-TC-004733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004734 |  | PASS | test_data/TD-TC-004734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004736 |  | PASS | test_data/TD-TC-004736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004737 |  | PASS | test_data/TD-TC-004737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004744 |  | PASS | test_data/TD-TC-004744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004745 |  | PASS | test_data/TD-TC-004745.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004746 |  | PASS | test_data/TD-TC-004746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004747 |  | PASS | test_data/TD-TC-004747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004748 |  | PASS | step 1: test_data/TD-TC-004748.step1.purchase.json; step 2: test_data/TD-TC-004748.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004749 |  | PASS | step 1: test_data/TD-TC-004749.step1.purchase.json; step 2: test_data/TD-TC-004749.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004750 |  | PASS | step 1: test_data/TD-TC-004750.step1.purchase.json; step 2: test_data/TD-TC-004750.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004751 |  | PASS | step 1: test_data/TD-TC-004751.step1.purchase.json; step 2: test_data/TD-TC-004751.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004752 |  | PASS | step 1: test_data/TD-TC-004752.step1.purchase.json; step 2: test_data/TD-TC-004752.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004753 |  | PASS | step 1: test_data/TD-TC-004753.step1.purchase.json; step 2: test_data/TD-TC-004753.step2.timeout-reversal.json; step 3: test_data/TD-TC-004753.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004754 |  | PASS | step 1: test_data/TD-TC-004754.step1.purchase.json; step 2: test_data/TD-TC-004754.step2.timeout-reversal.json; step 3: test_data/TD-TC-004754.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004755 |  | PASS | step 1: test_data/TD-TC-004755.step1.purchase.json; step 2: test_data/TD-TC-004755.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004756 |  | PASS | step 1: test_data/TD-TC-004756.step1.purchase.json; step 2: test_data/TD-TC-004756.step2.timeout-reversal.json; step 3: test_data/TD-TC-004756.step3.timeout-reversal.json; step 4: test_data/TD-TC-004756.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004757 |  | PASS | step 1: test_data/TD-TC-004757.step1.purchase.json; step 2: test_data/TD-TC-004757.step2.reversal.json; step 3: test_data/TD-TC-004757.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004758 |  | PASS | step 1: test_data/TD-TC-004758.step1.purchase.json; step 2: test_data/TD-TC-004758.step2.timeout-reversal.json; step 3: test_data/TD-TC-004758.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004759 |  | PASS | step 1: test_data/TD-TC-004759.step1.purchase.json; step 2: test_data/TD-TC-004759.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004762 |  | PASS | test_data/TD-TC-004762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004764 |  | PASS | test_data/TD-TC-004764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004765 |  | PASS | test_data/TD-TC-004765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005066 |  | PASS | test_data/TD-TC-005066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005067 |  | PASS | test_data/TD-TC-005067.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005068 |  | PASS | test_data/TD-TC-005068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005069 |  | PASS | step 1: test_data/TD-TC-005069.step1.return.json; step 2: test_data/TD-TC-005069.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005070 |  | PASS | step 1: test_data/TD-TC-005070.step1.return.json; step 2: test_data/TD-TC-005070.step2.void-return.json; step 3: test_data/TD-TC-005070.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005071 |  | PASS | step 1: test_data/TD-TC-005071.step1.return.json; step 2: test_data/TD-TC-005071.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005072 |  | PASS | test_data/TD-TC-005072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005080 |  | PASS | test_data/TD-TC-005080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005081 |  | PASS | test_data/TD-TC-005081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005082 |  | PASS | test_data/TD-TC-005082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005083 |  | PASS | step 1: test_data/TD-TC-005083.step1.return.json; step 2: test_data/TD-TC-005083.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005084 |  | PASS | step 1: test_data/TD-TC-005084.step1.return.json; step 2: test_data/TD-TC-005084.step2.void-return.json; step 3: test_data/TD-TC-005084.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005085 |  | PASS | step 1: test_data/TD-TC-005085.step1.return.json; step 2: test_data/TD-TC-005085.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-005086 |  | PASS | test_data/TD-TC-005086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005042 |  | PASS | test_data/TD-TC-005042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005043 |  | PASS | test_data/TD-TC-005043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005044 |  | PASS | test_data/TD-TC-005044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005045 |  | PASS | step 1: test_data/TD-TC-005045.step1.return.json; step 2: test_data/TD-TC-005045.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005046 |  | PASS | step 1: test_data/TD-TC-005046.step1.return.json; step 2: test_data/TD-TC-005046.step2.void-return.json; step 3: test_data/TD-TC-005046.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005047 |  | PASS | step 1: test_data/TD-TC-005047.step1.return.json; step 2: test_data/TD-TC-005047.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005048 |  | PASS | test_data/TD-TC-005048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005050 |  | PASS | test_data/TD-TC-005050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005122 |  | PASS | test_data/TD-TC-005122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005051 |  | PASS | test_data/TD-TC-005051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005052 |  | PASS | test_data/TD-TC-005052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005053 |  | PASS | test_data/TD-TC-005053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005054 |  | PASS | step 1: test_data/TD-TC-005054.step1.return.json; step 2: test_data/TD-TC-005054.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005055 |  | PASS | step 1: test_data/TD-TC-005055.step1.return.json; step 2: test_data/TD-TC-005055.step2.void-return.json; step 3: test_data/TD-TC-005055.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005056 |  | PASS | step 1: test_data/TD-TC-005056.step1.return.json; step 2: test_data/TD-TC-005056.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005057 |  | PASS | test_data/TD-TC-005057.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005123 |  | PASS | test_data/TD-TC-005123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005073 |  | PASS | test_data/TD-TC-005073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005074 |  | PASS | test_data/TD-TC-005074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005075 |  | PASS | test_data/TD-TC-005075.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005076 |  | PASS | step 1: test_data/TD-TC-005076.step1.return.json; step 2: test_data/TD-TC-005076.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005077 |  | PASS | step 1: test_data/TD-TC-005077.step1.return.json; step 2: test_data/TD-TC-005077.step2.void-return.json; step 3: test_data/TD-TC-005077.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005078 |  | PASS | step 1: test_data/TD-TC-005078.step1.return.json; step 2: test_data/TD-TC-005078.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005079 |  | PASS | test_data/TD-TC-005079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005059 |  | PASS | test_data/TD-TC-005059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005060 |  | PASS | test_data/TD-TC-005060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005061 |  | PASS | test_data/TD-TC-005061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005062 |  | PASS | step 1: test_data/TD-TC-005062.step1.return.json; step 2: test_data/TD-TC-005062.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005063 |  | PASS | step 1: test_data/TD-TC-005063.step1.return.json; step 2: test_data/TD-TC-005063.step2.void-return.json; step 3: test_data/TD-TC-005063.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005064 |  | PASS | step 1: test_data/TD-TC-005064.step1.return.json; step 2: test_data/TD-TC-005064.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EEB0DF38 | BUYPASS ATL105 STAR Debit | TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-EEB0DF38 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 STAR Debit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004988** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004988.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004989** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004989.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004990** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004990.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004991** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004991.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004992** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004992.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004992.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004992.step2.cancellation.json`
  - **TC-004993** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004993.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004993.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004993.step2.completion.json`
  - **TC-004994** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004994.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004994.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004994.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004994.step3.reversal.json`
  - **TC-004995** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004995.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004995.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004995.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004995.step3.timeout-reversal.json`
  - **TC-004996** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004996.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004996.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004996.step2.completion.json`
  - **TC-004997** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004997.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004997.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004997.step2.completion.json`
  - **TC-004998** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004998.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004998.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004998.step2.cancellation.json`
  - **TC-004999** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-004999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004999.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004999.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004999.step2.split-tender.json`
  - **TC-005000** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-005000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005000.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005000.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005000.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005000.step3.cancellation.json`
  - **TC-005001** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-005001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005001.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005001.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005001.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005001.step3.totals.json`
  - **TC-005002** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-005002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005002.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005002.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005002.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005002.step3.totals.json`
  - **TC-005003** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-005003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005003.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005003.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005003.step2.totals.json`
  - **TC-005004** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-005004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005004.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005004.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005004.step2.completion.json`
  - **TC-005005** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe — TC-005005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005005.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005024** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005024.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005025** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005025.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005026** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005026.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005027** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005027.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005028** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005028.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005028.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005028.step2.cancellation.json`
  - **TC-005029** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005029.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005029.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005029.step2.completion.json`
  - **TC-005030** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005030.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005030.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005030.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005030.step3.reversal.json`
  - **TC-005031** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005031.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005031.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005031.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005031.step3.timeout-reversal.json`
  - **TC-005032** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005032.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005032.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005032.step2.completion.json`
  - **TC-005033** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005033.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005033.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005033.step2.completion.json`
  - **TC-005034** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005034.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005034.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005034.step2.cancellation.json`
  - **TC-005035** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005035.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005035.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005035.step2.split-tender.json`
  - **TC-005036** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005036.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005036.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005036.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005036.step3.cancellation.json`
  - **TC-005037** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005037.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005037.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005037.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005037.step3.totals.json`
  - **TC-005038** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005038.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005038.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005038.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005038.step3.totals.json`
  - **TC-005039** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005039.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005039.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005039.step2.totals.json`
  - **TC-005040** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005040.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005040.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005040.step2.completion.json`
  - **TC-005041** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device — TC-005041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005041.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004927** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004927.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004928** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004928.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004929** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004929.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004930** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004930.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004931** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004931.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004931.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004931.step2.cancellation.json`
  - **TC-004932** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004932.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004932.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004932.step2.completion.json`
  - **TC-004933** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004933.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004933.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004933.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004933.step3.reversal.json`
  - **TC-004934** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004934.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004934.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004934.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004934.step3.timeout-reversal.json`
  - **TC-004935** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004935.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004935.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004935.step2.completion.json`
  - **TC-004936** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004936.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004936.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004936.step2.completion.json`
  - **TC-004937** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004937.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004937.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004937.step2.cancellation.json`
  - **TC-004938** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004938.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004938.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004938.step2.split-tender.json`
  - **TC-004939** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004939.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004939.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004939.step2.completion.json`
  - **TC-004940** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004940.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004940.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004940.step2.completion.json`
  - **TC-004941** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004941.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004941.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004941.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004941.step3.cancellation.json`
  - **TC-004942** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004942.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004942.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004942.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004942.step3.totals.json`
  - **TC-004943** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004943.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004943.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004943.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004943.step3.totals.json`
  - **TC-004944** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004944.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004944.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004944.step2.totals.json`
  - **TC-004945** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004945.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004946** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004946.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004946.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004946.step2.completion.json`
  - **TC-004948** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-004948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004948.json` — 4 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005128** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip — TC-005128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005128.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004949** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004949.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004950** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004950.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004951** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004951.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004952** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004952.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004953** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004953.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004953.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004953.step2.cancellation.json`
  - **TC-004954** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004954.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004954.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004954.step2.completion.json`
  - **TC-004955** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004955.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004955.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004955.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004955.step3.reversal.json`
  - **TC-004956** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004956.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004956.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004956.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004956.step3.timeout-reversal.json`
  - **TC-004957** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004957.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004957.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004957.step2.completion.json`
  - **TC-004958** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004958.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004958.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004958.step2.completion.json`
  - **TC-004959** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004959.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004959.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004959.step2.cancellation.json`
  - **TC-004960** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004960.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004960.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004960.step2.split-tender.json`
  - **TC-004961** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004961.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004961.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004961.step2.completion.json`
  - **TC-004962** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004962.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004962.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004962.step2.completion.json`
  - **TC-004963** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004963.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004963.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004963.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004963.step3.cancellation.json`
  - **TC-004964** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004964.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004964.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004964.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004964.step3.totals.json`
  - **TC-004965** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004965.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004965.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004965.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004965.step3.totals.json`
  - **TC-004966** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004966.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004966.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004966.step2.totals.json`
  - **TC-004967** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004967.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004968** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-004968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004968.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004968.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004968.step2.completion.json`
  - **TC-005120** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-005120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005120.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-005126** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip — TC-005126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005126.json` — 4 segments, 34 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005006** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005006.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005007** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005007.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005008** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005008.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005009** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005009.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005010** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005010.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005010.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005010.step2.cancellation.json`
  - **TC-005011** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005011.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005011.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005011.step2.completion.json`
  - **TC-005012** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005012.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005012.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005012.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005012.step3.reversal.json`
  - **TC-005013** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005013.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005013.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005013.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005013.step3.timeout-reversal.json`
  - **TC-005014** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005014.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005014.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005014.step2.completion.json`
  - **TC-005015** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005015.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005015.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005015.step2.completion.json`
  - **TC-005016** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005016.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005016.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005016.step2.cancellation.json`
  - **TC-005017** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005017.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005017.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005017.step2.split-tender.json`
  - **TC-005018** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005018.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005018.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005018.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005018.step3.cancellation.json`
  - **TC-005019** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005019.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005019.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005019.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005019.step3.totals.json`
  - **TC-005020** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005020.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005020.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005020.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005020.step3.totals.json`
  - **TC-005021** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005021.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005021.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005021.step2.totals.json`
  - **TC-005022** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005022.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005022.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005022.step2.completion.json`
  - **TC-005023** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback — TC-005023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005023.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004970** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004970.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004971** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004971.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004972** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004972.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004973** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004973.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004974** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004974.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004974.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004974.step2.cancellation.json`
  - **TC-004975** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004975.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004975.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004975.step2.completion.json`
  - **TC-004976** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004976.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004976.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004976.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004976.step3.reversal.json`
  - **TC-004977** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004977.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004977.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004977.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004977.step3.timeout-reversal.json`
  - **TC-004978** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004978.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004978.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004978.step2.completion.json`
  - **TC-004979** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004979.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004979.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004979.step2.completion.json`
  - **TC-004980** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004980.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004980.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004980.step2.cancellation.json`
  - **TC-004981** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004981.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004981.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004981.step2.split-tender.json`
  - **TC-004982** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004982.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004982.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004982.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004982.step3.cancellation.json`
  - **TC-004983** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004983.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004983.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004983.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004983.step3.totals.json`
  - **TC-004984** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004984.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004984.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004984.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004984.step3.totals.json`
  - **TC-004985** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004985.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004985.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004985.step2.totals.json`
  - **TC-004986** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe — TC-004986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004986.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004986.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004986.step2.completion.json`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005105** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe — TC-005105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005105.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005106** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe — TC-005106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005106.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005107** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe — TC-005107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005107.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005108** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe — TC-005108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005108.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-005108.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005108.step2.totals.json`
  - **TC-005109** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe — TC-005109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005109.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005115** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-005115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005115.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005116** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-005116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005116.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005117** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-005117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005117.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005118** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-005118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005118.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-005118.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005118.step2.totals.json`
  - **TC-005119** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-005119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005119.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005087** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005087.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005088** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005088.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005089** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005089.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005090** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005090.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-005090.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005090.step2.totals.json`
  - **TC-005091** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005091.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005093** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005093.json` — 4 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005121** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005121.json` — 4 segments, 31 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005124** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip — TC-005124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005124.json` — 4 segments, 32 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005094** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip — TC-005094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005094.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005095** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip — TC-005095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005095.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005096** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip — TC-005096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005096.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005097** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip — TC-005097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005097.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-005097.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005097.step2.totals.json`
  - **TC-005098** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip — TC-005098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005098.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005127** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip — TC-005127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005127.json` — 4 segments, 33 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005110** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback — TC-005110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005110.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005111** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback — TC-005111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005112** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback — TC-005112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005112.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005113** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback — TC-005113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005113.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-005113.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005113.step2.totals.json`
  - **TC-005114** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback — TC-005114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005114.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005100** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe — TC-005100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005100.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005101** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe — TC-005101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005101.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005102** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe — TC-005102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005102.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-005103** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe — TC-005103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005103.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-005103.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005103.step2.totals.json`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004766** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004766.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004767** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004767.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004768** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004768.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004770** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004770.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004771** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004771.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004772** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004772.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004773** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004773.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004774** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004774.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004776** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004776.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004777** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004777.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004784** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004784.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004785** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004785.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004786** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004786.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004787** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004787.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004788** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004788.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004788.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004788.step2.reversal.json`
  - **TC-004789** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004789.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004789.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004789.step2.timeout-reversal.json`
  - **TC-004790** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004790.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004790.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004790.step2.void.json`
  - **TC-004791** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004791.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004791.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004791.step2.timeout-reversal.json`
  - **TC-004792** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004792.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004792.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004792.step2.split-tender.json`
  - **TC-004793** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004793.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004793.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004793.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004793.step3.timeout-reversal.json`
  - **TC-004794** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004794.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004794.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004794.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004794.step3.purchase.json`
  - **TC-004795** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004795.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004795.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004795.step2.timeout-reversal.json`
  - **TC-004796** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004796.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004796.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004796.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004796.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004796.step4.timeout-reversal.json`
  - **TC-004797** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004797.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004797.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004797.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004797.step3.totals.json`
  - **TC-004798** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004798.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004798.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004798.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004798.step3.totals.json`
  - **TC-004799** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004799.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004799.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004799.step2.totals.json`
  - **TC-004801** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004801.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004802** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004802.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004804** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004804.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004805** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004805.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004886** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004886.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004887** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004887.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004888** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004888.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004890** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004890.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004891** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004891.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004892** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004892.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004893** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004893.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004894** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004894.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004896** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004896.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004897** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004897.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004904** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004904.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004905** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004905.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004906** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004907** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004907.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004908** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004908.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004909** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004909.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004909.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004909.step2.reversal.json`
  - **TC-004910** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004910.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004910.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004910.step2.timeout-reversal.json`
  - **TC-004911** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004911.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004911.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004911.step2.void.json`
  - **TC-004912** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004912.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004912.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004912.step2.timeout-reversal.json`
  - **TC-004913** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004913.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004913.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004913.step2.split-tender.json`
  - **TC-004914** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004914.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004914.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004914.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004914.step3.timeout-reversal.json`
  - **TC-004915** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004915.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004915.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004915.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004915.step3.purchase.json`
  - **TC-004916** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004916.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004916.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004916.step2.timeout-reversal.json`
  - **TC-004917** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004917.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004917.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004917.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004917.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004917.step4.timeout-reversal.json`
  - **TC-004918** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004918.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004918.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004918.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004918.step3.totals.json`
  - **TC-004919** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004919.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004919.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004919.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004919.step3.totals.json`
  - **TC-004920** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004920.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004920.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004920.step2.totals.json`
  - **TC-004922** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004922.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004923** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004923.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004925** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004925.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004926** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004926.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004846** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004846.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004847** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004847.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004848** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004848.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004850** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004850.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004851** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004851.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004852** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004852.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004853** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004853.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004854** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004854.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004856** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004856.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004857** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004857.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004864** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004864.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004865** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004865.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004866** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004866.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004867** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004867.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004868** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004868.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004868.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004868.step2.reversal.json`
  - **TC-004869** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004869.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004869.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004869.step2.timeout-reversal.json`
  - **TC-004870** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004870.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004870.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004870.step2.void.json`
  - **TC-004871** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004871.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004871.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004871.step2.timeout-reversal.json`
  - **TC-004872** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004872.step1.purchase.json` — 3 segments, 71 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004872.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004872.step2.split-tender.json`
  - **TC-004873** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004873.step1.purchase.json` — 3 segments, 108 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004873.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004873.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004873.step3.timeout-reversal.json`
  - **TC-004874** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004874.step1.purchase.json` — 3 segments, 108 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004874.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004874.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004874.step3.purchase.json`
  - **TC-004875** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004875.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004875.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004875.step2.timeout-reversal.json`
  - **TC-004876** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004876.step1.purchase.json` — 3 segments, 144 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004876.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004876.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004876.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004876.step4.timeout-reversal.json`
  - **TC-004877** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004877.step1.purchase.json` — 4 segments, 86 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004877.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004877.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004877.step3.totals.json`
  - **TC-004878** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004878.step1.purchase.json` — 4 segments, 86 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004878.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004878.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004878.step3.totals.json`
  - **TC-004879** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004879.step1.purchase.json` — 4 segments, 53 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004879.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004879.step2.totals.json`
  - **TC-004882** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004882.json` — 3 segments, 39 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004884** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004884.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-004885** — BUYPASS ATL105 STAR Debit Purchase/Capture – Credential on File — TC-004885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004885.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004637** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004637.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004638** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004638.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004639** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004639.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004641** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004641.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004642** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004642.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004643** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004643.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004644** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004644.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004645** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004645.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004647** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004647.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004648** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004648.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004655** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004655.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004656** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004656.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004657** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004657.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004658** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004658.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004659** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004659.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004661** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004661.json` — 4 segments, 42 elements (17 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004662** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004662.json` — 4 segments, 39 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004663** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004663.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004664** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004664.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004664.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004664.step2.reversal.json`
  - **TC-004665** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004665.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004665.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004665.step2.timeout-reversal.json`
  - **TC-004666** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004666.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004666.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004666.step2.void.json`
  - **TC-004667** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004667.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004667.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004667.step2.timeout-reversal.json`
  - **TC-004668** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004668.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004668.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004668.step2.split-tender.json`
  - **TC-004669** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004669.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004669.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004669.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004669.step3.timeout-reversal.json`
  - **TC-004670** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004670.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004670.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004670.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004670.step3.purchase.json`
  - **TC-004671** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004671.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004671.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004671.step2.timeout-reversal.json`
  - **TC-004672** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004672.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004672.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004672.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004672.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004672.step4.timeout-reversal.json`
  - **TC-004673** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004673.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004673.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004673.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004673.step3.totals.json`
  - **TC-004674** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004674.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004674.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004674.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004674.step3.totals.json`
  - **TC-004675** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004675.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004675.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004675.step2.totals.json`
  - **TC-004678** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004678.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004680** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004680.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004681** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004681.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004682** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004682.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004683** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004683.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004684** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-004684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004684.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005125** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip — TC-005125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005125.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004685** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004685.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004686** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004686.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004687** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004687.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004689** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004689.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004690** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004690.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004691** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004691.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004692** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004692.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004693** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004693.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004695** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004695.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004696** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004696.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004703** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004703.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004704** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004704.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004705** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004705.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004707** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004707.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004708** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004708.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004708.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004708.step2.reversal.json`
  - **TC-004709** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004709.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004709.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004709.step2.timeout-reversal.json`
  - **TC-004710** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004710.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004710.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004710.step2.void.json`
  - **TC-004711** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004711.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004711.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004711.step2.timeout-reversal.json`
  - **TC-004712** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004712.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004712.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004712.step2.split-tender.json`
  - **TC-004713** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004713.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004713.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004713.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004713.step3.timeout-reversal.json`
  - **TC-004714** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004714.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004714.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004714.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004714.step3.purchase.json`
  - **TC-004715** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004715.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004715.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004715.step2.timeout-reversal.json`
  - **TC-004716** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004716.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004716.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004716.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004716.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004716.step4.timeout-reversal.json`
  - **TC-004717** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004717.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004717.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004717.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004717.step3.totals.json`
  - **TC-004718** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004718.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004718.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004718.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004718.step3.totals.json`
  - **TC-004719** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004719.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004719.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004719.step2.totals.json`
  - **TC-004722** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004722.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004724** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004724.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004725** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip — TC-004725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004725.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004806** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004806.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004807** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004807.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004808** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004808.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004810** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004810.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004811** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004811.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004812** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004812.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004813** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004813.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004814** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004814.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004816** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004816.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004817** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004817.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004824** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004824.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004825** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004825.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004826** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004826.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004827** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004827.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004828** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004828.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004828.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004828.step2.reversal.json`
  - **TC-004829** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004829.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004829.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004829.step2.timeout-reversal.json`
  - **TC-004830** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004830.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004830.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004830.step2.void.json`
  - **TC-004831** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004831.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004831.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004831.step2.timeout-reversal.json`
  - **TC-004832** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004832.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004832.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004832.step2.split-tender.json`
  - **TC-004833** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004833.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004833.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004833.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004833.step3.timeout-reversal.json`
  - **TC-004834** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004834.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004834.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004834.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004834.step3.purchase.json`
  - **TC-004835** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004835.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004835.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004835.step2.timeout-reversal.json`
  - **TC-004836** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004836.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004836.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004836.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004836.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004836.step4.timeout-reversal.json`
  - **TC-004837** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004837.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004837.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004837.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004837.step3.totals.json`
  - **TC-004838** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004838.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004838.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004838.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004838.step3.totals.json`
  - **TC-004839** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004839.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004839.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004839.step2.totals.json`
  - **TC-004841** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004841.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004842** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004842.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004844** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004844.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004845** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback — TC-004845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004845.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004726** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004726.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004727** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004727.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004728** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004728.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004730** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004730.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004731** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004731.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004732** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004732.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004733** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004733.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004734** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004734.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004736** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004736.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004737** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004737.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004744** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004744.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004745** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004745.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004746** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004746.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004747** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004747.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004748** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004748.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004748.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004748.step2.reversal.json`
  - **TC-004749** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004749.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004749.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004749.step2.timeout-reversal.json`
  - **TC-004750** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004750.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004750.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004750.step2.void.json`
  - **TC-004751** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004751.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004751.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004751.step2.timeout-reversal.json`
  - **TC-004752** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004752.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004752.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004752.step2.split-tender.json`
  - **TC-004753** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004753.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004753.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004753.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004753.step3.timeout-reversal.json`
  - **TC-004754** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004754.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004754.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004754.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004754.step3.purchase.json`
  - **TC-004755** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004755.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004755.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004755.step2.timeout-reversal.json`
  - **TC-004756** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004756.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004756.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004756.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004756.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004756.step4.timeout-reversal.json`
  - **TC-004757** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004757.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004757.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004757.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004757.step3.totals.json`
  - **TC-004758** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004758.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004758.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004758.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004758.step3.totals.json`
  - **TC-004759** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004759.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004759.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004759.step2.totals.json`
  - **TC-004762** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004762.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004764** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004764.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004765** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe — TC-004765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004765.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005066** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005066.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005067** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005067.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005068** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005068.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005069** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005069.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005069.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005069.step2.void-return.json`
  - **TC-005070** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005070.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005070.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005070.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005070.step3.totals.json`
  - **TC-005071** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005071.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005071.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005071.step2.totals.json`
  - **TC-005072** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe — TC-005072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005072.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005080** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005080.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005081** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005081.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005082** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005083** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005083.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005083.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005083.step2.void-return.json`
  - **TC-005084** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005084.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005084.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005084.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005084.step3.totals.json`
  - **TC-005085** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005085.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005085.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005085.step2.totals.json`
  - **TC-005086** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device — TC-005086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005086.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005042** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005042.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005043** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005043.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005044** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005044.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005045** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005045.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005045.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005045.step2.void-return.json`
  - **TC-005046** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005046.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005046.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005046.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005046.step3.totals.json`
  - **TC-005047** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005047.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005047.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005047.step2.totals.json`
  - **TC-005048** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005048.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005050** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005050.json` — 4 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005122** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip — TC-005122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005122.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005051** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005051.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005052** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005052.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005053** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005053.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005054** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005054.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005054.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005054.step2.void-return.json`
  - **TC-005055** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005055.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005055.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005055.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005055.step3.totals.json`
  - **TC-005056** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005056.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005056.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005056.step2.totals.json`
  - **TC-005057** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005057.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005123** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip — TC-005123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005123.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005073** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005073.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005074** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005074.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005075** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005075.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005076** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005076.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005076.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005076.step2.void-return.json`
  - **TC-005077** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005077.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005077.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005077.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005077.step3.totals.json`
  - **TC-005078** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005078.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005078.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005078.step2.totals.json`
  - **TC-005079** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback — TC-005079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005079.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005059** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe — TC-005059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005059.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005060** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe — TC-005060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005060.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005061** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe — TC-005061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005061.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005062** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe — TC-005062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005062.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005062.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005062.step2.void-return.json`
  - **TC-005063** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe — TC-005063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005063.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005063.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005063.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005063.step3.totals.json`
  - **TC-005064** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe — TC-005064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005064.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005064.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005064.step2.totals.json`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-STAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
