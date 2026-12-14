# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-67eebde16d` · Filter `full-atl105` · Selection `{"network": ["SAFEWAY"], "platform": ["BUYPASS"], "program": ["STORED_VALUE"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:34:05.429077+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:34:06.873184+00:00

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
| Total scenarios / test cases | 212 / 228 |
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
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006911 |  | PASS | test_data/TD-TC-006911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006913 |  | PASS | test_data/TD-TC-006913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006914 |  | PASS | test_data/TD-TC-006914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006915 |  | PASS | test_data/TD-TC-006915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006917 |  | PASS | test_data/TD-TC-006917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006918 |  | PASS | test_data/TD-TC-006918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006922 |  | PASS | test_data/TD-TC-006922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006923 |  | PASS | test_data/TD-TC-006923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006924 |  | PASS | test_data/TD-TC-006924.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006925 |  | PASS | step 1: test_data/TD-TC-006925.step1.auth-only.json; step 2: test_data/TD-TC-006925.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006926 |  | PASS | step 1: test_data/TD-TC-006926.step1.auth-only.json; step 2: test_data/TD-TC-006926.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006927 |  | PASS | step 1: test_data/TD-TC-006927.step1.auth-only.json; step 2: test_data/TD-TC-006927.step2.completion.json; step 3: test_data/TD-TC-006927.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006928 |  | PASS | step 1: test_data/TD-TC-006928.step1.auth-only.json; step 2: test_data/TD-TC-006928.step2.completion.json; step 3: test_data/TD-TC-006928.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006929 |  | PASS | step 1: test_data/TD-TC-006929.step1.auth-only.json; step 2: test_data/TD-TC-006929.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006930 |  | PASS | step 1: test_data/TD-TC-006930.step1.auth-only.json; step 2: test_data/TD-TC-006930.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006931 |  | PASS | step 1: test_data/TD-TC-006931.step1.auth-only.json; step 2: test_data/TD-TC-006931.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006932 |  | PASS | step 1: test_data/TD-TC-006932.step1.auth-only.json; step 2: test_data/TD-TC-006932.step2.cancellation.json; step 3: test_data/TD-TC-006932.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006933 |  | PASS | step 1: test_data/TD-TC-006933.step1.auth-only.json; step 2: test_data/TD-TC-006933.step2.cancellation.json; step 3: test_data/TD-TC-006933.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006934 |  | PASS | step 1: test_data/TD-TC-006934.step1.auth-only.json; step 2: test_data/TD-TC-006934.step2.completion.json; step 3: test_data/TD-TC-006934.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006935 |  | PASS | step 1: test_data/TD-TC-006935.step1.auth-only.json; step 2: test_data/TD-TC-006935.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006937 |  | PASS | step 1: test_data/TD-TC-006937.step1.auth-only.json; step 2: test_data/TD-TC-006937.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006938 |  | PASS | test_data/TD-TC-006938.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006939 |  | PASS | test_data/TD-TC-006939.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006941 |  | PASS | test_data/TD-TC-006941.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006974 |  | PASS | test_data/TD-TC-006974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006976 |  | PASS | test_data/TD-TC-006976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006977 |  | PASS | test_data/TD-TC-006977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006978 |  | PASS | test_data/TD-TC-006978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006980 |  | PASS | test_data/TD-TC-006980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006981 |  | PASS | test_data/TD-TC-006981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006985 |  | PASS | test_data/TD-TC-006985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006986 |  | PASS | test_data/TD-TC-006986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006987 |  | PASS | test_data/TD-TC-006987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006988 |  | PASS | test_data/TD-TC-006988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006989 |  | PASS | step 1: test_data/TD-TC-006989.step1.auth-only.json; step 2: test_data/TD-TC-006989.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006990 |  | PASS | step 1: test_data/TD-TC-006990.step1.auth-only.json; step 2: test_data/TD-TC-006990.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006991 |  | PASS | step 1: test_data/TD-TC-006991.step1.auth-only.json; step 2: test_data/TD-TC-006991.step2.completion.json; step 3: test_data/TD-TC-006991.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006992 |  | PASS | step 1: test_data/TD-TC-006992.step1.auth-only.json; step 2: test_data/TD-TC-006992.step2.completion.json; step 3: test_data/TD-TC-006992.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006993 |  | PASS | step 1: test_data/TD-TC-006993.step1.auth-only.json; step 2: test_data/TD-TC-006993.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006994 |  | PASS | step 1: test_data/TD-TC-006994.step1.auth-only.json; step 2: test_data/TD-TC-006994.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006995 |  | PASS | step 1: test_data/TD-TC-006995.step1.auth-only.json; step 2: test_data/TD-TC-006995.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006996 |  | PASS | step 1: test_data/TD-TC-006996.step1.auth-only.json; step 2: test_data/TD-TC-006996.step2.cancellation.json; step 3: test_data/TD-TC-006996.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006997 |  | PASS | step 1: test_data/TD-TC-006997.step1.auth-only.json; step 2: test_data/TD-TC-006997.step2.cancellation.json; step 3: test_data/TD-TC-006997.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006998 |  | PASS | step 1: test_data/TD-TC-006998.step1.auth-only.json; step 2: test_data/TD-TC-006998.step2.completion.json; step 3: test_data/TD-TC-006998.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006999 |  | PASS | step 1: test_data/TD-TC-006999.step1.auth-only.json; step 2: test_data/TD-TC-006999.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007001 |  | PASS | step 1: test_data/TD-TC-007001.step1.auth-only.json; step 2: test_data/TD-TC-007001.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007002 |  | PASS | test_data/TD-TC-007002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007003 |  | PASS | test_data/TD-TC-007003.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007005 |  | PASS | test_data/TD-TC-007005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007091 |  | PASS | test_data/TD-TC-007091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006874 |  | PASS | test_data/TD-TC-006874.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006876 |  | PASS | test_data/TD-TC-006876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006877 |  | PASS | test_data/TD-TC-006877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006878 |  | PASS | test_data/TD-TC-006878.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006880 |  | PASS | test_data/TD-TC-006880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006881 |  | PASS | test_data/TD-TC-006881.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006885 |  | PASS | test_data/TD-TC-006885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006886 |  | PASS | test_data/TD-TC-006886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006887 |  | PASS | test_data/TD-TC-006887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006888 |  | PASS | test_data/TD-TC-006888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006889 |  | PASS | test_data/TD-TC-006889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006890 |  | PASS | test_data/TD-TC-006890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006891 |  | PASS | step 1: test_data/TD-TC-006891.step1.auth-only.json; step 2: test_data/TD-TC-006891.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006892 |  | PASS | step 1: test_data/TD-TC-006892.step1.auth-only.json; step 2: test_data/TD-TC-006892.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006893 |  | PASS | step 1: test_data/TD-TC-006893.step1.auth-only.json; step 2: test_data/TD-TC-006893.step2.completion.json; step 3: test_data/TD-TC-006893.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006894 |  | PASS | step 1: test_data/TD-TC-006894.step1.auth-only.json; step 2: test_data/TD-TC-006894.step2.completion.json; step 3: test_data/TD-TC-006894.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006895 |  | PASS | step 1: test_data/TD-TC-006895.step1.auth-only.json; step 2: test_data/TD-TC-006895.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006896 |  | PASS | step 1: test_data/TD-TC-006896.step1.auth-only.json; step 2: test_data/TD-TC-006896.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006897 |  | PASS | step 1: test_data/TD-TC-006897.step1.auth-only.json; step 2: test_data/TD-TC-006897.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006898 |  | PASS | step 1: test_data/TD-TC-006898.step1.auth-only.json; step 2: test_data/TD-TC-006898.step2.cancellation.json; step 3: test_data/TD-TC-006898.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006899 |  | PASS | step 1: test_data/TD-TC-006899.step1.auth-only.json; step 2: test_data/TD-TC-006899.step2.cancellation.json; step 3: test_data/TD-TC-006899.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006900 |  | PASS | step 1: test_data/TD-TC-006900.step1.auth-only.json; step 2: test_data/TD-TC-006900.step2.completion.json; step 3: test_data/TD-TC-006900.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006901 |  | PASS | step 1: test_data/TD-TC-006901.step1.auth-only.json; step 2: test_data/TD-TC-006901.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006903 |  | PASS | step 1: test_data/TD-TC-006903.step1.auth-only.json; step 2: test_data/TD-TC-006903.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006905 |  | PASS | test_data/TD-TC-006905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006907 |  | PASS | test_data/TD-TC-006907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006908 |  | PASS | test_data/TD-TC-006908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006909 |  | PASS | test_data/TD-TC-006909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006910 |  | PASS | test_data/TD-TC-006910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006942 |  | PASS | test_data/TD-TC-006942.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006944 |  | PASS | test_data/TD-TC-006944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006945 |  | PASS | test_data/TD-TC-006945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006946 |  | PASS | test_data/TD-TC-006946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006948 |  | PASS | test_data/TD-TC-006948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006949 |  | PASS | test_data/TD-TC-006949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006953 |  | PASS | test_data/TD-TC-006953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006954 |  | PASS | test_data/TD-TC-006954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006955 |  | PASS | test_data/TD-TC-006955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006956 |  | PASS | test_data/TD-TC-006956.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006957 |  | PASS | step 1: test_data/TD-TC-006957.step1.auth-only.json; step 2: test_data/TD-TC-006957.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006958 |  | PASS | step 1: test_data/TD-TC-006958.step1.auth-only.json; step 2: test_data/TD-TC-006958.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006959 |  | PASS | step 1: test_data/TD-TC-006959.step1.auth-only.json; step 2: test_data/TD-TC-006959.step2.completion.json; step 3: test_data/TD-TC-006959.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006960 |  | PASS | step 1: test_data/TD-TC-006960.step1.auth-only.json; step 2: test_data/TD-TC-006960.step2.completion.json; step 3: test_data/TD-TC-006960.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006961 |  | PASS | step 1: test_data/TD-TC-006961.step1.auth-only.json; step 2: test_data/TD-TC-006961.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006962 |  | PASS | step 1: test_data/TD-TC-006962.step1.auth-only.json; step 2: test_data/TD-TC-006962.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006963 |  | PASS | step 1: test_data/TD-TC-006963.step1.auth-only.json; step 2: test_data/TD-TC-006963.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006964 |  | PASS | step 1: test_data/TD-TC-006964.step1.auth-only.json; step 2: test_data/TD-TC-006964.step2.cancellation.json; step 3: test_data/TD-TC-006964.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006965 |  | PASS | step 1: test_data/TD-TC-006965.step1.auth-only.json; step 2: test_data/TD-TC-006965.step2.cancellation.json; step 3: test_data/TD-TC-006965.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006966 |  | PASS | step 1: test_data/TD-TC-006966.step1.auth-only.json; step 2: test_data/TD-TC-006966.step2.completion.json; step 3: test_data/TD-TC-006966.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006967 |  | PASS | step 1: test_data/TD-TC-006967.step1.auth-only.json; step 2: test_data/TD-TC-006967.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006969 |  | PASS | step 1: test_data/TD-TC-006969.step1.auth-only.json; step 2: test_data/TD-TC-006969.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006970 |  | PASS | test_data/TD-TC-006970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006971 |  | PASS | test_data/TD-TC-006971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL | business_scenario | request | TC-006973 |  | PASS | test_data/TD-TC-006973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007022 |  | PASS | test_data/TD-TC-007022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007023 |  | PASS | step 1: test_data/TD-TC-007023.step1.balance-inquiry.json; step 2: test_data/TD-TC-007023.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007024 |  | PASS | test_data/TD-TC-007024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007028 |  | PASS | test_data/TD-TC-007028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007029 |  | PASS | step 1: test_data/TD-TC-007029.step1.balance-inquiry.json; step 2: test_data/TD-TC-007029.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007030 |  | PASS | test_data/TD-TC-007030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-007019 |  | PASS | test_data/TD-TC-007019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-007020 |  | PASS | step 1: test_data/TD-TC-007020.step1.balance-inquiry.json; step 2: test_data/TD-TC-007020.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-007025 |  | PASS | test_data/TD-TC-007025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-007026 |  | PASS | step 1: test_data/TD-TC-007026.step1.balance-inquiry.json; step 2: test_data/TD-TC-007026.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-007027 |  | PASS | test_data/TD-TC-007027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006840 |  | PASS | test_data/TD-TC-006840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006841 |  | PASS | test_data/TD-TC-006841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006842 |  | PASS | step 1: test_data/TD-TC-006842.step1.purchase.json; step 2: test_data/TD-TC-006842.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006843 |  | PASS | step 1: test_data/TD-TC-006843.step1.purchase.json; step 2: test_data/TD-TC-006843.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006844 |  | PASS | step 1: test_data/TD-TC-006844.step1.purchase.json; step 2: test_data/TD-TC-006844.step2.timeout-reversal.json; step 3: test_data/TD-TC-006844.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006845 |  | PASS | step 1: test_data/TD-TC-006845.step1.purchase.json; step 2: test_data/TD-TC-006845.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006846 |  | PASS | step 1: test_data/TD-TC-006846.step1.purchase.json; step 2: test_data/TD-TC-006846.step2.timeout-reversal.json; step 3: test_data/TD-TC-006846.step3.timeout-reversal.json; step 4: test_data/TD-TC-006846.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006847 |  | PASS | step 1: test_data/TD-TC-006847.step1.purchase.json; step 2: test_data/TD-TC-006847.step2.reversal.json; step 3: test_data/TD-TC-006847.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006848 |  | PASS | step 1: test_data/TD-TC-006848.step1.purchase.json; step 2: test_data/TD-TC-006848.step2.timeout-reversal.json; step 3: test_data/TD-TC-006848.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006849 |  | PASS | step 1: test_data/TD-TC-006849.step1.purchase.json; step 2: test_data/TD-TC-006849.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006851 |  | PASS | test_data/TD-TC-006851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006863 |  | PASS | test_data/TD-TC-006863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006864 |  | PASS | test_data/TD-TC-006864.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006865 |  | PASS | step 1: test_data/TD-TC-006865.step1.purchase.json; step 2: test_data/TD-TC-006865.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006866 |  | PASS | step 1: test_data/TD-TC-006866.step1.purchase.json; step 2: test_data/TD-TC-006866.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006867 |  | PASS | step 1: test_data/TD-TC-006867.step1.purchase.json; step 2: test_data/TD-TC-006867.step2.timeout-reversal.json; step 3: test_data/TD-TC-006867.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006868 |  | PASS | step 1: test_data/TD-TC-006868.step1.purchase.json; step 2: test_data/TD-TC-006868.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006869 |  | PASS | step 1: test_data/TD-TC-006869.step1.purchase.json; step 2: test_data/TD-TC-006869.step2.timeout-reversal.json; step 3: test_data/TD-TC-006869.step3.timeout-reversal.json; step 4: test_data/TD-TC-006869.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006870 |  | PASS | step 1: test_data/TD-TC-006870.step1.purchase.json; step 2: test_data/TD-TC-006870.step2.reversal.json; step 3: test_data/TD-TC-006870.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006871 |  | PASS | step 1: test_data/TD-TC-006871.step1.purchase.json; step 2: test_data/TD-TC-006871.step2.timeout-reversal.json; step 3: test_data/TD-TC-006871.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006872 |  | PASS | step 1: test_data/TD-TC-006872.step1.purchase.json; step 2: test_data/TD-TC-006872.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006873 |  | PASS | test_data/TD-TC-006873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006829 |  | PASS | test_data/TD-TC-006829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006830 |  | PASS | test_data/TD-TC-006830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006831 |  | PASS | step 1: test_data/TD-TC-006831.step1.purchase.json; step 2: test_data/TD-TC-006831.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006832 |  | PASS | step 1: test_data/TD-TC-006832.step1.purchase.json; step 2: test_data/TD-TC-006832.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006833 |  | PASS | step 1: test_data/TD-TC-006833.step1.purchase.json; step 2: test_data/TD-TC-006833.step2.timeout-reversal.json; step 3: test_data/TD-TC-006833.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006834 |  | PASS | step 1: test_data/TD-TC-006834.step1.purchase.json; step 2: test_data/TD-TC-006834.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006835 |  | PASS | step 1: test_data/TD-TC-006835.step1.purchase.json; step 2: test_data/TD-TC-006835.step2.timeout-reversal.json; step 3: test_data/TD-TC-006835.step3.timeout-reversal.json; step 4: test_data/TD-TC-006835.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006836 |  | PASS | step 1: test_data/TD-TC-006836.step1.purchase.json; step 2: test_data/TD-TC-006836.step2.reversal.json; step 3: test_data/TD-TC-006836.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006837 |  | PASS | step 1: test_data/TD-TC-006837.step1.purchase.json; step 2: test_data/TD-TC-006837.step2.timeout-reversal.json; step 3: test_data/TD-TC-006837.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006838 |  | PASS | step 1: test_data/TD-TC-006838.step1.purchase.json; step 2: test_data/TD-TC-006838.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006852 |  | PASS | test_data/TD-TC-006852.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006853 |  | PASS | test_data/TD-TC-006853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006854 |  | PASS | step 1: test_data/TD-TC-006854.step1.purchase.json; step 2: test_data/TD-TC-006854.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006855 |  | PASS | step 1: test_data/TD-TC-006855.step1.purchase.json; step 2: test_data/TD-TC-006855.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006856 |  | PASS | step 1: test_data/TD-TC-006856.step1.purchase.json; step 2: test_data/TD-TC-006856.step2.timeout-reversal.json; step 3: test_data/TD-TC-006856.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006857 |  | PASS | step 1: test_data/TD-TC-006857.step1.purchase.json; step 2: test_data/TD-TC-006857.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006858 |  | PASS | step 1: test_data/TD-TC-006858.step1.purchase.json; step 2: test_data/TD-TC-006858.step2.timeout-reversal.json; step 3: test_data/TD-TC-006858.step3.timeout-reversal.json; step 4: test_data/TD-TC-006858.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006859 |  | PASS | step 1: test_data/TD-TC-006859.step1.purchase.json; step 2: test_data/TD-TC-006859.step2.reversal.json; step 3: test_data/TD-TC-006859.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006860 |  | PASS | step 1: test_data/TD-TC-006860.step1.purchase.json; step 2: test_data/TD-TC-006860.step2.timeout-reversal.json; step 3: test_data/TD-TC-006860.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006861 |  | PASS | step 1: test_data/TD-TC-006861.step1.purchase.json; step 2: test_data/TD-TC-006861.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL | business_scenario | request | TC-006862 |  | PASS | test_data/TD-TC-006862.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007010 |  | PASS | test_data/TD-TC-007010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007011 |  | PASS | step 1: test_data/TD-TC-007011.step1.return.json; step 2: test_data/TD-TC-007011.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007012 |  | PASS | test_data/TD-TC-007012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007016 |  | PASS | test_data/TD-TC-007016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007017 |  | PASS | step 1: test_data/TD-TC-007017.step1.return.json; step 2: test_data/TD-TC-007017.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007018 |  | PASS | test_data/TD-TC-007018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE | business_scenario | request | TC-007006 |  | PASS | test_data/TD-TC-007006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE | business_scenario | request | TC-007007 |  | PASS | step 1: test_data/TD-TC-007007.step1.return.json; step 2: test_data/TD-TC-007007.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE | business_scenario | request | TC-007009 |  | PASS | step 1: test_data/TD-TC-007009.step1.return.json; step 2: test_data/TD-TC-007009.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL | business_scenario | request | TC-007013 |  | PASS | test_data/TD-TC-007013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL | business_scenario | request | TC-007014 |  | PASS | step 1: test_data/TD-TC-007014.step1.return.json; step 2: test_data/TD-TC-007014.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL | business_scenario | request | TC-007015 |  | PASS | test_data/TD-TC-007015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007034 |  | PASS | test_data/TD-TC-007034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007035 |  | PASS | step 1: test_data/TD-TC-007035.step1.sv-activation.json; step 2: test_data/TD-TC-007035.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007036 |  | PASS | test_data/TD-TC-007036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-007040 |  | PASS | test_data/TD-TC-007040.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-007041 |  | PASS | step 1: test_data/TD-TC-007041.step1.sv-activation.json; step 2: test_data/TD-TC-007041.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-007042 |  | PASS | test_data/TD-TC-007042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-007031 |  | PASS | test_data/TD-TC-007031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-007032 |  | PASS | step 1: test_data/TD-TC-007032.step1.sv-activation.json; step 2: test_data/TD-TC-007032.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL | business_scenario | request | TC-007037 |  | PASS | test_data/TD-TC-007037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL | business_scenario | request | TC-007038 |  | PASS | step 1: test_data/TD-TC-007038.step1.sv-activation.json; step 2: test_data/TD-TC-007038.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL | business_scenario | request | TC-007039 |  | PASS | test_data/TD-TC-007039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007058 |  | PASS | test_data/TD-TC-007058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007059 |  | PASS | step 1: test_data/TD-TC-007059.step1.sv-balance-merge.json; step 2: test_data/TD-TC-007059.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007060 |  | PASS | test_data/TD-TC-007060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-007064 |  | PASS | test_data/TD-TC-007064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-007065 |  | PASS | step 1: test_data/TD-TC-007065.step1.sv-balance-merge.json; step 2: test_data/TD-TC-007065.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-007066 |  | PASS | test_data/TD-TC-007066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-007055 |  | PASS | test_data/TD-TC-007055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-007056 |  | PASS | step 1: test_data/TD-TC-007056.step1.sv-balance-merge.json; step 2: test_data/TD-TC-007056.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-007061 |  | PASS | test_data/TD-TC-007061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-007062 |  | PASS | step 1: test_data/TD-TC-007062.step1.sv-balance-merge.json; step 2: test_data/TD-TC-007062.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-007063 |  | PASS | test_data/TD-TC-007063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007046 |  | PASS | test_data/TD-TC-007046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007047 |  | PASS | step 1: test_data/TD-TC-007047.step1.sv-deactivation.json; step 2: test_data/TD-TC-007047.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007048 |  | PASS | test_data/TD-TC-007048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-007052 |  | PASS | test_data/TD-TC-007052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-007053 |  | PASS | step 1: test_data/TD-TC-007053.step1.sv-deactivation.json; step 2: test_data/TD-TC-007053.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-007054 |  | PASS | test_data/TD-TC-007054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-007043 |  | PASS | test_data/TD-TC-007043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-007044 |  | PASS | step 1: test_data/TD-TC-007044.step1.sv-deactivation.json; step 2: test_data/TD-TC-007044.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-007049 |  | PASS | test_data/TD-TC-007049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-007050 |  | PASS | step 1: test_data/TD-TC-007050.step1.sv-deactivation.json; step 2: test_data/TD-TC-007050.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-007051 |  | PASS | test_data/TD-TC-007051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007082 |  | PASS | test_data/TD-TC-007082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007083 |  | PASS | step 1: test_data/TD-TC-007083.step1.sv-recharge.json; step 2: test_data/TD-TC-007083.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007084 |  | PASS | test_data/TD-TC-007084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-007088 |  | PASS | test_data/TD-TC-007088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-007089 |  | PASS | step 1: test_data/TD-TC-007089.step1.sv-recharge.json; step 2: test_data/TD-TC-007089.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-007090 |  | PASS | test_data/TD-TC-007090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-007079 |  | PASS | test_data/TD-TC-007079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-007080 |  | PASS | step 1: test_data/TD-TC-007080.step1.sv-recharge.json; step 2: test_data/TD-TC-007080.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-007094 |  | PASS | test_data/TD-TC-007094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL | business_scenario | request | TC-007085 |  | PASS | test_data/TD-TC-007085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL | business_scenario | request | TC-007086 |  | PASS | step 1: test_data/TD-TC-007086.step1.sv-recharge.json; step 2: test_data/TD-TC-007086.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL | business_scenario | request | TC-007087 |  | PASS | test_data/TD-TC-007087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007070 |  | PASS | test_data/TD-TC-007070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007071 |  | PASS | step 1: test_data/TD-TC-007071.step1.sv-replace-card.json; step 2: test_data/TD-TC-007071.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007072 |  | PASS | test_data/TD-TC-007072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-007076 |  | PASS | test_data/TD-TC-007076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-007077 |  | PASS | step 1: test_data/TD-TC-007077.step1.sv-replace-card.json; step 2: test_data/TD-TC-007077.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-007078 |  | PASS | test_data/TD-TC-007078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-007067 |  | PASS | test_data/TD-TC-007067.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-007068 |  | PASS | step 1: test_data/TD-TC-007068.step1.sv-replace-card.json; step 2: test_data/TD-TC-007068.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-007093 |  | PASS | test_data/TD-TC-007093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-007073 |  | PASS | test_data/TD-TC-007073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-007074 |  | PASS | step 1: test_data/TD-TC-007074.step1.sv-replace-card.json; step 2: test_data/TD-TC-007074.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-007075 |  | PASS | test_data/TD-TC-007075.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-007092 |  | PASS | test_data/TD-TC-007092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F955361E | BUYPASS ATL105 Safeway Stored Value | TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F955361E — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Safeway Stored Value
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006911** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006911.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006913** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006913.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006914** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006914.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006915** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006915.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006917** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006917.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006918** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006918.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006922** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006922.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006923** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006923.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006924** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006924.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006925** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006925.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006925.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006925.step2.cancellation.json`
  - **TC-006926** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006926.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006926.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006926.step2.completion.json`
  - **TC-006927** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006927.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006927.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006927.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006927.step3.reversal.json`
  - **TC-006928** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006928.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006928.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006928.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006928.step3.timeout-reversal.json`
  - **TC-006929** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006929.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006929.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006929.step2.completion.json`
  - **TC-006930** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006930.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006930.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006930.step2.completion.json`
  - **TC-006931** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006931.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006931.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006931.step2.split-tender.json`
  - **TC-006932** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006932.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006932.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006932.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006932.step3.cancellation.json`
  - **TC-006933** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006933.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006933.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006933.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006933.step3.totals.json`
  - **TC-006934** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006934.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006934.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006934.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006934.step3.totals.json`
  - **TC-006935** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006935.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006935.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006935.step2.totals.json`
  - **TC-006937** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006937.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006937.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006937.step2.completion.json`
  - **TC-006938** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006938.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006939** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006939.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006941** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006941.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006974** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006974.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006976** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006976.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006977** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006977.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006978** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006978.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006980** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006980.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006981** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006981.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006985** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006985.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006986** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006986.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006987** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006987.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006988** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006988.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006989** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006989.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006989.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006989.step2.cancellation.json`
  - **TC-006990** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006990.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006990.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006990.step2.completion.json`
  - **TC-006991** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006991.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006991.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006991.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006991.step3.reversal.json`
  - **TC-006992** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006992.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006992.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006992.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006992.step3.timeout-reversal.json`
  - **TC-006993** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006993.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006993.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006993.step2.completion.json`
  - **TC-006994** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006994.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006994.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006994.step2.completion.json`
  - **TC-006995** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006995.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006995.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006995.step2.split-tender.json`
  - **TC-006996** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006996.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006996.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006996.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006996.step3.cancellation.json`
  - **TC-006997** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006997.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006997.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006997.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006997.step3.totals.json`
  - **TC-006998** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006998.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006998.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006998.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006998.step3.totals.json`
  - **TC-006999** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006999.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006999.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006999.step2.totals.json`
  - **TC-007001** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-007001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007001.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007001.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007001.step2.completion.json`
  - **TC-007002** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-007002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007002.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007003** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-007003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007003.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007005** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-007005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007005.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007091** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-007091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007091.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 128` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006874** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006874.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006876** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006876.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006877** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006877.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006878** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006878.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006880** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006880.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006881** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006881.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006885** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006885.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006886** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006886.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006887** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006887.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006888** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006888.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006889** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006889.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006890** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006890.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006891** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006891.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006891.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006891.step2.cancellation.json`
  - **TC-006892** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006892.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006892.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006892.step2.completion.json`
  - **TC-006893** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006893.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006893.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006893.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006893.step3.reversal.json`
  - **TC-006894** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006894.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006894.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006894.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006894.step3.timeout-reversal.json`
  - **TC-006895** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006895.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006895.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006895.step2.completion.json`
  - **TC-006896** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006896.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006896.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006896.step2.completion.json`
  - **TC-006897** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006897.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006897.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006897.step2.split-tender.json`
  - **TC-006898** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006898.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006898.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006898.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006898.step3.cancellation.json`
  - **TC-006899** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006899.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006899.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006899.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006899.step3.totals.json`
  - **TC-006900** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006900.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006900.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006900.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006900.step3.totals.json`
  - **TC-006901** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006901.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006901.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006901.step2.totals.json`
  - **TC-006903** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006903.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006903.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006903.step2.completion.json`
  - **TC-006905** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006905.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006907** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006907.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006908** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006908.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006909** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006909.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006910** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe — TC-006910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006910.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006942** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006942.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006944** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006944.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006945** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006945.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006946** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006946.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006948** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006948.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006949** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006949.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006953** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006953.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006954** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006954.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006955** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006955.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006956** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006956.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006957** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006957.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006957.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006957.step2.cancellation.json`
  - **TC-006958** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006958.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006958.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006958.step2.completion.json`
  - **TC-006959** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006959.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006959.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006959.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006959.step3.reversal.json`
  - **TC-006960** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006960.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006960.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006960.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006960.step3.timeout-reversal.json`
  - **TC-006961** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006961.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006961.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006961.step2.completion.json`
  - **TC-006962** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006962.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006962.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006962.step2.completion.json`
  - **TC-006963** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006963.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006963.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006963.step2.split-tender.json`
  - **TC-006964** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006964.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006964.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006964.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006964.step3.cancellation.json`
  - **TC-006965** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006965.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006965.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006965.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006965.step3.totals.json`
  - **TC-006966** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006966.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006966.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006966.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006966.step3.totals.json`
  - **TC-006967** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006967.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006967.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006967.step2.totals.json`
  - **TC-006969** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006969.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006969.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006969.step2.completion.json`
  - **TC-006970** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006970.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006971** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006971.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006973** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed — TC-006973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006973.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007022** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-007022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007022.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007023** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-007023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007023.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007023.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007023.step2.totals.json`
  - **TC-007024** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-007024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007024.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007028** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-007028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007028.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007029** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-007029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007029.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007029.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007029.step2.totals.json`
  - **TC-007030** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-007030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007030.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007019** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe — TC-007019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007019.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007020** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe — TC-007020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007020.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007020.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007020.step2.totals.json`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007025** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed — TC-007025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007025.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007026** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed — TC-007026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007026.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007026.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007026.step2.totals.json`
  - **TC-007027** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed — TC-007027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007027.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006840** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006840.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006841** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006841.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006842** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006842.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006842.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006842.step2.reversal.json`
  - **TC-006843** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006843.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006843.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006843.step2.timeout-reversal.json`
  - **TC-006844** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006844.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006844.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006844.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006844.step3.purchase.json`
  - **TC-006845** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006845.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006845.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006845.step2.timeout-reversal.json`
  - **TC-006846** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006846.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006846.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006846.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006846.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006846.step4.timeout-reversal.json`
  - **TC-006847** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006847.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006847.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006847.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006847.step3.totals.json`
  - **TC-006848** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006848.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006848.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006848.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006848.step3.totals.json`
  - **TC-006849** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006849.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006849.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006849.step2.totals.json`
  - **TC-006851** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006851.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006863** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006863.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006864** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006864.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006865** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006865.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006865.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006865.step2.reversal.json`
  - **TC-006866** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006866.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006866.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006866.step2.timeout-reversal.json`
  - **TC-006867** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006867.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006867.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006867.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006867.step3.purchase.json`
  - **TC-006868** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006868.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006868.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006868.step2.timeout-reversal.json`
  - **TC-006869** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006869.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006869.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006869.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006869.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006869.step4.timeout-reversal.json`
  - **TC-006870** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006870.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006870.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006870.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006870.step3.totals.json`
  - **TC-006871** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006871.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006871.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006871.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006871.step3.totals.json`
  - **TC-006872** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006872.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006872.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006872.step2.totals.json`
  - **TC-006873** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006873.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006829** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006829.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006830** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006830.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006831** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006831.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006831.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006831.step2.reversal.json`
  - **TC-006832** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006832.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006832.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006832.step2.timeout-reversal.json`
  - **TC-006833** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006833.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006833.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006833.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006833.step3.purchase.json`
  - **TC-006834** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006834.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006834.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006834.step2.timeout-reversal.json`
  - **TC-006835** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006835.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006835.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006835.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006835.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006835.step4.timeout-reversal.json`
  - **TC-006836** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006836.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006836.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006836.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006836.step3.totals.json`
  - **TC-006837** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006837.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006837.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006837.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006837.step3.totals.json`
  - **TC-006838** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe — TC-006838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006838.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006838.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006838.step2.totals.json`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006852** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006852.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006853** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006853.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006854** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006854.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006854.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006854.step2.reversal.json`
  - **TC-006855** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006855.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006855.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006855.step2.timeout-reversal.json`
  - **TC-006856** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006856.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006856.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006856.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006856.step3.purchase.json`
  - **TC-006857** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006857.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006857.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006857.step2.timeout-reversal.json`
  - **TC-006858** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006858.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006858.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006858.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006858.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006858.step4.timeout-reversal.json`
  - **TC-006859** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006859.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006859.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006859.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006859.step3.totals.json`
  - **TC-006860** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006860.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006860.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006860.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006860.step3.totals.json`
  - **TC-006861** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006861.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006861.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006861.step2.totals.json`
  - **TC-006862** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed — TC-006862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006862.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007010** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-007010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007010.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007011** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-007011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007011.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007011.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007011.step2.totals.json`
  - **TC-007012** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-007012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007012.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007016** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-007016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007016.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007017** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-007017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007017.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007017.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007017.step2.totals.json`
  - **TC-007018** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-007018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007018.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007006** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe — TC-007006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007006.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007007** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe — TC-007007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007007.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007007.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007007.step2.totals.json`
  - **TC-007009** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe — TC-007009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007009.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007009.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007009.step2.void-return.json`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007013** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed — TC-007013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007013.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007014** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed — TC-007014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007014.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007014.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007014.step2.totals.json`
  - **TC-007015** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed — TC-007015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007015.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007034** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe — TC-007034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007034.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007035** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe — TC-007035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007035.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-007035.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007035.step2.totals.json`
  - **TC-007036** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe — TC-007036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007036.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007040** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device — TC-007040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007040.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007041** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device — TC-007041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007041.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-007041.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007041.step2.totals.json`
  - **TC-007042** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device — TC-007042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007042.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007031** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe — TC-007031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007031.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007032** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe — TC-007032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007032.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-007032.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007032.step2.totals.json`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007037** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed — TC-007037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007037.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007038** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed — TC-007038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007038.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-007038.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007038.step2.totals.json`
  - **TC-007039** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed — TC-007039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007039.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007058** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe — TC-007058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007058.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007059** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe — TC-007059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007059.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-007059.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007059.step2.totals.json`
  - **TC-007060** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe — TC-007060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007060.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007064** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-007064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007064.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007065** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-007065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007065.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-007065.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007065.step2.totals.json`
  - **TC-007066** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-007066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007066.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007055** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe — TC-007055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007055.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007056** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe — TC-007056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007056.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-007056.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007056.step2.totals.json`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007061** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed — TC-007061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007061.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007062** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed — TC-007062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007062.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-007062.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007062.step2.totals.json`
  - **TC-007063** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed — TC-007063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007063.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007046** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe — TC-007046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007046.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007047** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe — TC-007047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007047.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-007047.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007047.step2.totals.json`
  - **TC-007048** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe — TC-007048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007048.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007052** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device — TC-007052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007052.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007053** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device — TC-007053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007053.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-007053.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007053.step2.totals.json`
  - **TC-007054** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device — TC-007054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007054.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007043** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe — TC-007043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007043.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007044** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe — TC-007044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007044.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-007044.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007044.step2.totals.json`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007049** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed — TC-007049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007049.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007050** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed — TC-007050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007050.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-007050.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007050.step2.totals.json`
  - **TC-007051** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed — TC-007051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007051.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007082** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe — TC-007082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007083** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe — TC-007083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007083.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-007083.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007083.step2.totals.json`
  - **TC-007084** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe — TC-007084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007084.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007088** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-007088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007088.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007089** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-007089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007089.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-007089.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007089.step2.totals.json`
  - **TC-007090** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-007090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007090.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007079** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe — TC-007079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007079.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007080** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe — TC-007080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007080.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-007080.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007080.step2.totals.json`
  - **TC-007094** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe — TC-007094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007094.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007085** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed — TC-007085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007085.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007086** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed — TC-007086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007086.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-007086.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007086.step2.totals.json`
  - **TC-007087** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed — TC-007087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007087.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007070** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe — TC-007070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007070.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007071** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe — TC-007071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007071.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-007071.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007071.step2.totals.json`
  - **TC-007072** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe — TC-007072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007072.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007076** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device — TC-007076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007076.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007077** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device — TC-007077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007077.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-007077.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007077.step2.totals.json`
  - **TC-007078** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device — TC-007078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007078.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007067** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe — TC-007067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007067.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007068** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe — TC-007068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007068.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-007068.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007068.step2.totals.json`
  - **TC-007093** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe — TC-007093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007093.json` — 3 segments, 21 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007073** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed — TC-007073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007073.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007074** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed — TC-007074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007074.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-007074.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007074.step2.totals.json`
  - **TC-007075** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed — TC-007075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007075.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007092** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed — TC-007092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007092.json` — 3 segments, 22 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 077` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@MCC_6051** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@MCC_6211** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-SAFEWAY-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Safeway Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
