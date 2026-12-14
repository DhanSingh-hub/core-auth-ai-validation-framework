# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-8f06197896` · Filter `full-atl105` · Selection `{"network": ["KENTUCKY"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:16:47.208391+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:16:48.855065+00:00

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
| Total scenarios / test cases | 112 / 183 |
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
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021992 |  | REJECTED_FINAL | test_data/TD-TC-021992.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021993 |  | REJECTED_FINAL | test_data/TD-TC-021993.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021994 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021994.step1.auth-only.json; step 2: test_data/TD-TC-021994.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021995 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021995.step1.auth-only.json; step 2: test_data/TD-TC-021995.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021996 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021996.step1.auth-only.json; step 2: test_data/TD-TC-021996.step2.completion.json; step 3: test_data/TD-TC-021996.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021997 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021997.step1.auth-only.json; step 2: test_data/TD-TC-021997.step2.completion.json; step 3: test_data/TD-TC-021997.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021998 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021998.step1.auth-only.json; step 2: test_data/TD-TC-021998.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021999 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021999.step1.auth-only.json; step 2: test_data/TD-TC-021999.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022000 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022000.step1.auth-only.json; step 2: test_data/TD-TC-022000.step2.cancellation.json; step 3: test_data/TD-TC-022000.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022001 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022001.step1.auth-only.json; step 2: test_data/TD-TC-022001.step2.cancellation.json; step 3: test_data/TD-TC-022001.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022002 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022002.step1.auth-only.json; step 2: test_data/TD-TC-022002.step2.completion.json; step 3: test_data/TD-TC-022002.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022003 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022003.step1.auth-only.json; step 2: test_data/TD-TC-022003.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022004 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022004.step1.auth-only.json; step 2: test_data/TD-TC-022004.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022005 |  | REJECTED_FINAL | test_data/TD-TC-022005.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022020 |  | REJECTED_FINAL | test_data/TD-TC-022020.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022021 |  | REJECTED_FINAL | test_data/TD-TC-022021.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022022 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022022.step1.auth-only.json; step 2: test_data/TD-TC-022022.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022023 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022023.step1.auth-only.json; step 2: test_data/TD-TC-022023.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022024 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022024.step1.auth-only.json; step 2: test_data/TD-TC-022024.step2.completion.json; step 3: test_data/TD-TC-022024.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022025 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022025.step1.auth-only.json; step 2: test_data/TD-TC-022025.step2.completion.json; step 3: test_data/TD-TC-022025.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022026 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022026.step1.auth-only.json; step 2: test_data/TD-TC-022026.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022027 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022027.step1.auth-only.json; step 2: test_data/TD-TC-022027.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022028 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022028.step1.auth-only.json; step 2: test_data/TD-TC-022028.step2.cancellation.json; step 3: test_data/TD-TC-022028.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022029 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022029.step1.auth-only.json; step 2: test_data/TD-TC-022029.step2.cancellation.json; step 3: test_data/TD-TC-022029.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022030 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022030.step1.auth-only.json; step 2: test_data/TD-TC-022030.step2.completion.json; step 3: test_data/TD-TC-022030.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022031 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022031.step1.auth-only.json; step 2: test_data/TD-TC-022031.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022032 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022032.step1.auth-only.json; step 2: test_data/TD-TC-022032.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022033 |  | REJECTED_FINAL | test_data/TD-TC-022033.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021978 |  | REJECTED_FINAL | test_data/TD-TC-021978.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021979 |  | REJECTED_FINAL | test_data/TD-TC-021979.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021980 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021980.step1.auth-only.json; step 2: test_data/TD-TC-021980.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021981 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021981.step1.auth-only.json; step 2: test_data/TD-TC-021981.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021982 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021982.step1.auth-only.json; step 2: test_data/TD-TC-021982.step2.completion.json; step 3: test_data/TD-TC-021982.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021983 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021983.step1.auth-only.json; step 2: test_data/TD-TC-021983.step2.completion.json; step 3: test_data/TD-TC-021983.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021984 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021984.step1.auth-only.json; step 2: test_data/TD-TC-021984.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021985 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021985.step1.auth-only.json; step 2: test_data/TD-TC-021985.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021986 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021986.step1.auth-only.json; step 2: test_data/TD-TC-021986.step2.cancellation.json; step 3: test_data/TD-TC-021986.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021987 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021987.step1.auth-only.json; step 2: test_data/TD-TC-021987.step2.cancellation.json; step 3: test_data/TD-TC-021987.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021988 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021988.step1.auth-only.json; step 2: test_data/TD-TC-021988.step2.completion.json; step 3: test_data/TD-TC-021988.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021989 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021989.step1.auth-only.json; step 2: test_data/TD-TC-021989.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021990 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021990.step1.auth-only.json; step 2: test_data/TD-TC-021990.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022006 |  | REJECTED_FINAL | test_data/TD-TC-022006.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022007 |  | REJECTED_FINAL | test_data/TD-TC-022007.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022008 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022008.step1.auth-only.json; step 2: test_data/TD-TC-022008.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022009 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022009.step1.auth-only.json; step 2: test_data/TD-TC-022009.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022010 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022010.step1.auth-only.json; step 2: test_data/TD-TC-022010.step2.completion.json; step 3: test_data/TD-TC-022010.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022011 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022011.step1.auth-only.json; step 2: test_data/TD-TC-022011.step2.completion.json; step 3: test_data/TD-TC-022011.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022012 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022012.step1.auth-only.json; step 2: test_data/TD-TC-022012.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022013 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022013.step1.auth-only.json; step 2: test_data/TD-TC-022013.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022014 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022014.step1.auth-only.json; step 2: test_data/TD-TC-022014.step2.cancellation.json; step 3: test_data/TD-TC-022014.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022015 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022015.step1.auth-only.json; step 2: test_data/TD-TC-022015.step2.cancellation.json; step 3: test_data/TD-TC-022015.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022016 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022016.step1.auth-only.json; step 2: test_data/TD-TC-022016.step2.completion.json; step 3: test_data/TD-TC-022016.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022017 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022017.step1.auth-only.json; step 2: test_data/TD-TC-022017.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022018 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022018.step1.auth-only.json; step 2: test_data/TD-TC-022018.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL | business_scenario | request | TC-022019 |  | REJECTED_FINAL | test_data/TD-TC-022019.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022057 |  | REJECTED_FINAL | test_data/TD-TC-022057.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022058 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022058.step1.balance-inquiry.json; step 2: test_data/TD-TC-022058.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022059 |  | REJECTED_FINAL | test_data/TD-TC-022059.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022063 |  | REJECTED_FINAL | test_data/TD-TC-022063.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022064 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022064.step1.balance-inquiry.json; step 2: test_data/TD-TC-022064.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022065 |  | REJECTED_FINAL | test_data/TD-TC-022065.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-022054 |  | REJECTED_FINAL | test_data/TD-TC-022054.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-022055 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022055.step1.balance-inquiry.json; step 2: test_data/TD-TC-022055.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022060 |  | REJECTED_FINAL | test_data/TD-TC-022060.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022061 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022061.step1.balance-inquiry.json; step 2: test_data/TD-TC-022061.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022062 |  | REJECTED_FINAL | test_data/TD-TC-022062.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021887 |  | REJECTED_FINAL | test_data/TD-TC-021887.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021889 |  | REJECTED_FINAL | test_data/TD-TC-021889.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021890 |  | REJECTED_FINAL | test_data/TD-TC-021890.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021891 |  | REJECTED_FINAL | test_data/TD-TC-021891.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021893 |  | REJECTED_FINAL | test_data/TD-TC-021893.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021894 |  | REJECTED_FINAL | test_data/TD-TC-021894.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021898 |  | REJECTED_FINAL | test_data/TD-TC-021898.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021899 |  | REJECTED_FINAL | test_data/TD-TC-021899.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021900 |  | REJECTED_FINAL | test_data/TD-TC-021900.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021901 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021901.step1.purchase.json; step 2: test_data/TD-TC-021901.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021902 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021902.step1.purchase.json; step 2: test_data/TD-TC-021902.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021903 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021903.step1.purchase.json; step 2: test_data/TD-TC-021903.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021904 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021904.step1.purchase.json; step 2: test_data/TD-TC-021904.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021905 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021905.step1.purchase.json; step 2: test_data/TD-TC-021905.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021906 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021906.step1.purchase.json; step 2: test_data/TD-TC-021906.step2.timeout-reversal.json; step 3: test_data/TD-TC-021906.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021907 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021907.step1.purchase.json; step 2: test_data/TD-TC-021907.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021908 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021908.step1.purchase.json; step 2: test_data/TD-TC-021908.step2.timeout-reversal.json; step 3: test_data/TD-TC-021908.step3.timeout-reversal.json; step 4: test_data/TD-TC-021908.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021909 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021909.step1.purchase.json; step 2: test_data/TD-TC-021909.step2.reversal.json; step 3: test_data/TD-TC-021909.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021910 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021910.step1.purchase.json; step 2: test_data/TD-TC-021910.step2.timeout-reversal.json; step 3: test_data/TD-TC-021910.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021911 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021911.step1.purchase.json; step 2: test_data/TD-TC-021911.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021913 |  | REJECTED_FINAL | test_data/TD-TC-021913.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021914 |  | REJECTED_FINAL | test_data/TD-TC-021914.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021916 |  | REJECTED_FINAL | test_data/TD-TC-021916.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021948 |  | REJECTED_FINAL | test_data/TD-TC-021948.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021950 |  | REJECTED_FINAL | test_data/TD-TC-021950.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021951 |  | REJECTED_FINAL | test_data/TD-TC-021951.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021952 |  | REJECTED_FINAL | test_data/TD-TC-021952.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021954 |  | REJECTED_FINAL | test_data/TD-TC-021954.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021955 |  | REJECTED_FINAL | test_data/TD-TC-021955.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021959 |  | REJECTED_FINAL | test_data/TD-TC-021959.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021960 |  | REJECTED_FINAL | test_data/TD-TC-021960.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021961 |  | REJECTED_FINAL | test_data/TD-TC-021961.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021962 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021962.step1.purchase.json; step 2: test_data/TD-TC-021962.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021963 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021963.step1.purchase.json; step 2: test_data/TD-TC-021963.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021964 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021964.step1.purchase.json; step 2: test_data/TD-TC-021964.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021965 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021965.step1.purchase.json; step 2: test_data/TD-TC-021965.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021966 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021966.step1.purchase.json; step 2: test_data/TD-TC-021966.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021967 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021967.step1.purchase.json; step 2: test_data/TD-TC-021967.step2.timeout-reversal.json; step 3: test_data/TD-TC-021967.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021968 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021968.step1.purchase.json; step 2: test_data/TD-TC-021968.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021969 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021969.step1.purchase.json; step 2: test_data/TD-TC-021969.step2.timeout-reversal.json; step 3: test_data/TD-TC-021969.step3.timeout-reversal.json; step 4: test_data/TD-TC-021969.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021970 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021970.step1.purchase.json; step 2: test_data/TD-TC-021970.step2.reversal.json; step 3: test_data/TD-TC-021970.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021971 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021971.step1.purchase.json; step 2: test_data/TD-TC-021971.step2.timeout-reversal.json; step 3: test_data/TD-TC-021971.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021972 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021972.step1.purchase.json; step 2: test_data/TD-TC-021972.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021974 |  | REJECTED_FINAL | test_data/TD-TC-021974.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021975 |  | REJECTED_FINAL | test_data/TD-TC-021975.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021977 |  | REJECTED_FINAL | test_data/TD-TC-021977.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021851 |  | REJECTED_FINAL | test_data/TD-TC-021851.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021853 |  | REJECTED_FINAL | test_data/TD-TC-021853.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021854 |  | REJECTED_FINAL | test_data/TD-TC-021854.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021855 |  | REJECTED_FINAL | test_data/TD-TC-021855.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021857 |  | REJECTED_FINAL | test_data/TD-TC-021857.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021858 |  | REJECTED_FINAL | test_data/TD-TC-021858.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021862 |  | REJECTED_FINAL | test_data/TD-TC-021862.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021863 |  | REJECTED_FINAL | test_data/TD-TC-021863.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021864 |  | REJECTED_FINAL | test_data/TD-TC-021864.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021865 |  | REJECTED_FINAL | test_data/TD-TC-021865.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021866 |  | REJECTED_FINAL | test_data/TD-TC-021866.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021867 |  | REJECTED_FINAL | test_data/TD-TC-021867.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021868 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021868.step1.purchase.json; step 2: test_data/TD-TC-021868.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021869 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021869.step1.purchase.json; step 2: test_data/TD-TC-021869.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021870 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021870.step1.purchase.json; step 2: test_data/TD-TC-021870.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021871 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021871.step1.purchase.json; step 2: test_data/TD-TC-021871.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021872 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021872.step1.purchase.json; step 2: test_data/TD-TC-021872.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021873 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021873.step1.purchase.json; step 2: test_data/TD-TC-021873.step2.timeout-reversal.json; step 3: test_data/TD-TC-021873.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021874 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021874.step1.purchase.json; step 2: test_data/TD-TC-021874.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021875 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021875.step1.purchase.json; step 2: test_data/TD-TC-021875.step2.timeout-reversal.json; step 3: test_data/TD-TC-021875.step3.timeout-reversal.json; step 4: test_data/TD-TC-021875.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021876 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021876.step1.purchase.json; step 2: test_data/TD-TC-021876.step2.reversal.json; step 3: test_data/TD-TC-021876.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021877 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021877.step1.purchase.json; step 2: test_data/TD-TC-021877.step2.timeout-reversal.json; step 3: test_data/TD-TC-021877.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021878 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021878.step1.purchase.json; step 2: test_data/TD-TC-021878.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021881 |  | REJECTED_FINAL | test_data/TD-TC-021881.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021883 |  | REJECTED_FINAL | test_data/TD-TC-021883.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021884 |  | REJECTED_FINAL | test_data/TD-TC-021884.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021885 |  | REJECTED_FINAL | test_data/TD-TC-021885.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021886 |  | REJECTED_FINAL | test_data/TD-TC-021886.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021917 |  | REJECTED_FINAL | test_data/TD-TC-021917.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021919 |  | REJECTED_FINAL | test_data/TD-TC-021919.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021920 |  | REJECTED_FINAL | test_data/TD-TC-021920.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021921 |  | REJECTED_FINAL | test_data/TD-TC-021921.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021923 |  | REJECTED_FINAL | test_data/TD-TC-021923.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021924 |  | REJECTED_FINAL | test_data/TD-TC-021924.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021928 |  | REJECTED_FINAL | test_data/TD-TC-021928.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021929 |  | REJECTED_FINAL | test_data/TD-TC-021929.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021930 |  | REJECTED_FINAL | test_data/TD-TC-021930.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021931 |  | REJECTED_FINAL | test_data/TD-TC-021931.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021932 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021932.step1.purchase.json; step 2: test_data/TD-TC-021932.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021933 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021933.step1.purchase.json; step 2: test_data/TD-TC-021933.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021934 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021934.step1.purchase.json; step 2: test_data/TD-TC-021934.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021935 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021935.step1.purchase.json; step 2: test_data/TD-TC-021935.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021936 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021936.step1.purchase.json; step 2: test_data/TD-TC-021936.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021937 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021937.step1.purchase.json; step 2: test_data/TD-TC-021937.step2.timeout-reversal.json; step 3: test_data/TD-TC-021937.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021938 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021938.step1.purchase.json; step 2: test_data/TD-TC-021938.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021939 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021939.step1.purchase.json; step 2: test_data/TD-TC-021939.step2.timeout-reversal.json; step 3: test_data/TD-TC-021939.step3.timeout-reversal.json; step 4: test_data/TD-TC-021939.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021940 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021940.step1.purchase.json; step 2: test_data/TD-TC-021940.step2.reversal.json; step 3: test_data/TD-TC-021940.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021941 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021941.step1.purchase.json; step 2: test_data/TD-TC-021941.step2.timeout-reversal.json; step 3: test_data/TD-TC-021941.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021942 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021942.step1.purchase.json; step 2: test_data/TD-TC-021942.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021944 |  | REJECTED_FINAL | test_data/TD-TC-021944.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021945 |  | REJECTED_FINAL | test_data/TD-TC-021945.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL | business_scenario | request | TC-021947 |  | REJECTED_FINAL | test_data/TD-TC-021947.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022039 |  | REJECTED_FINAL | test_data/TD-TC-022039.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022040 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022040.step1.return.json; step 2: test_data/TD-TC-022040.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022041 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022041.step1.return.json; step 2: test_data/TD-TC-022041.step2.void-return.json; step 3: test_data/TD-TC-022041.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022042 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022042.step1.return.json; step 2: test_data/TD-TC-022042.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022043 |  | REJECTED_FINAL | test_data/TD-TC-022043.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022049 |  | REJECTED_FINAL | test_data/TD-TC-022049.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022050 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022050.step1.return.json; step 2: test_data/TD-TC-022050.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022051 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022051.step1.return.json; step 2: test_data/TD-TC-022051.step2.void-return.json; step 3: test_data/TD-TC-022051.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022052 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022052.step1.return.json; step 2: test_data/TD-TC-022052.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022053 |  | REJECTED_FINAL | test_data/TD-TC-022053.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE | business_scenario | request | TC-022034 |  | REJECTED_FINAL | test_data/TD-TC-022034.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE | business_scenario | request | TC-022035 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022035.step1.return.json; step 2: test_data/TD-TC-022035.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE | business_scenario | request | TC-022036 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022036.step1.return.json; step 2: test_data/TD-TC-022036.step2.void-return.json; step 3: test_data/TD-TC-022036.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE | business_scenario | request | TC-022037 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022037.step1.return.json; step 2: test_data/TD-TC-022037.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL | business_scenario | request | TC-022044 |  | REJECTED_FINAL | test_data/TD-TC-022044.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL | business_scenario | request | TC-022045 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022045.step1.return.json; step 2: test_data/TD-TC-022045.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL | business_scenario | request | TC-022046 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022046.step1.return.json; step 2: test_data/TD-TC-022046.step2.void-return.json; step 3: test_data/TD-TC-022046.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL | business_scenario | request | TC-022047 |  | REJECTED_FINAL | step 1: test_data/TD-TC-022047.step1.return.json; step 2: test_data/TD-TC-022047.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL | business_scenario | request | TC-022048 |  | REJECTED_FINAL | test_data/TD-TC-022048.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CF6B64 | BUYPASS ATL105 Kentucky EBT | TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-B3CF6B64 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Kentucky EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021992** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021992 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021992.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021993** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021993 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021993.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021994** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021994 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021994.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021994.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021994.step2.cancellation.json`
  - **TC-021995** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021995 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021995.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021995.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021995.step2.completion.json`
  - **TC-021996** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021996 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021996.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021996.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021996.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021996.step3.reversal.json`
  - **TC-021997** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021997 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021997.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021997.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021997.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021997.step3.timeout-reversal.json`
  - **TC-021998** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021998 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021998.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021998.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021998.step2.completion.json`
  - **TC-021999** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-021999 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021999.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021999.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021999.step2.completion.json`
  - **TC-022000** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-022000 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022000.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022000.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022000.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-022000.step3.cancellation.json`
  - **TC-022001** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-022001 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022001.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022001.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022001.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022001.step3.totals.json`
  - **TC-022002** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-022002 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022002.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022002.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022002.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022002.step3.totals.json`
  - **TC-022003** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-022003 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022003.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022003.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022003.step2.totals.json`
  - **TC-022004** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-022004 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022004.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022004.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022004.step2.completion.json`
  - **TC-022005** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe — TC-022005 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022005.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022020** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022020 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022020.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022021** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022021 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022021.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022022** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022022 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022022.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022022.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022022.step2.cancellation.json`
  - **TC-022023** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022023 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022023.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022023.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022023.step2.completion.json`
  - **TC-022024** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022024 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022024.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022024.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022024.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022024.step3.reversal.json`
  - **TC-022025** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022025 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022025.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022025.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022025.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022025.step3.timeout-reversal.json`
  - **TC-022026** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022026 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022026.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022026.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022026.step2.completion.json`
  - **TC-022027** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022027 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022027.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022027.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022027.step2.completion.json`
  - **TC-022028** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022028 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022028.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022028.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022028.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-022028.step3.cancellation.json`
  - **TC-022029** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022029 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022029.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022029.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022029.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022029.step3.totals.json`
  - **TC-022030** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022030 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022030.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022030.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022030.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022030.step3.totals.json`
  - **TC-022031** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022031 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022031.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022031.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022031.step2.totals.json`
  - **TC-022032** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022032 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022032.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022032.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022032.step2.completion.json`
  - **TC-022033** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device — TC-022033 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022033.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021978** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021978 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021978.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021979** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021979 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021979.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021980** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021980 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021980.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021980.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021980.step2.cancellation.json`
  - **TC-021981** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021981 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021981.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021981.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021981.step2.completion.json`
  - **TC-021982** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021982 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021982.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021982.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021982.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021982.step3.reversal.json`
  - **TC-021983** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021983 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021983.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021983.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021983.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021983.step3.timeout-reversal.json`
  - **TC-021984** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021984 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021984.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021984.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021984.step2.completion.json`
  - **TC-021985** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021985 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021985.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021985.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021985.step2.completion.json`
  - **TC-021986** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021986 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021986.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021986.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021986.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-021986.step3.cancellation.json`
  - **TC-021987** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021987 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021987.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021987.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021987.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021987.step3.totals.json`
  - **TC-021988** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021988 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021988.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021988.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021988.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021988.step3.totals.json`
  - **TC-021989** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021989 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021989.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021989.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021989.step2.totals.json`
  - **TC-021990** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe — TC-021990 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021990.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021990.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021990.step2.completion.json`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022006** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022006 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022006.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022007** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022007 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022007.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022008** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022008 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022008.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022008.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022008.step2.cancellation.json`
  - **TC-022009** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022009 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022009.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022009.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022009.step2.completion.json`
  - **TC-022010** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022010 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022010.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022010.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022010.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022010.step3.reversal.json`
  - **TC-022011** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022011 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022011.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022011.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022011.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022011.step3.timeout-reversal.json`
  - **TC-022012** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022012 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022012.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022012.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022012.step2.completion.json`
  - **TC-022013** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022013 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022013.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022013.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022013.step2.completion.json`
  - **TC-022014** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022014 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022014.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022014.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022014.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-022014.step3.cancellation.json`
  - **TC-022015** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022015 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022015.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022015.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-022015.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022015.step3.totals.json`
  - **TC-022016** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022016 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022016.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022016.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022016.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022016.step3.totals.json`
  - **TC-022017** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022017 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022017.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022017.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022017.step2.totals.json`
  - **TC-022018** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022018 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022018.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022018.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022018.step2.completion.json`
  - **TC-022019** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed — TC-022019 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022019.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022057** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022057 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022057.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022058** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022058 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022058.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022058.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022058.step2.totals.json`
  - **TC-022059** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022059 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022059.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022063** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022063 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022063.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022064** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022064 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022064.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022064.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022064.step2.totals.json`
  - **TC-022065** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022065 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022065.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022054** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe — TC-022054 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022054.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022055** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe — TC-022055 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022055.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022055.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022055.step2.totals.json`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022060** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed — TC-022060 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022060.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022061** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed — TC-022061 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022061.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022061.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022061.step2.totals.json`
  - **TC-022062** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed — TC-022062 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022062.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021887** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021887 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021887.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021889** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021889 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021889.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021890** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021890 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021890.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021891** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021891 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021891.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021893** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021893 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021893.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021894** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021894 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021894.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021898** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021898 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021898.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021899** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021899 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021899.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021900** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021900 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021900.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021901** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021901 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021901.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021901.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021901.step2.reversal.json`
  - **TC-021902** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021902 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021902.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021902.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021902.step2.timeout-reversal.json`
  - **TC-021903** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021903 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021903.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021903.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021903.step2.void.json`
  - **TC-021904** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021904 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021904.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021904.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021904.step2.timeout-reversal.json`
  - **TC-021905** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021905 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021905.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021905.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021905.step2.split-tender.json`
  - **TC-021906** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021906 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021906.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021906.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021906.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021906.step3.purchase.json`
  - **TC-021907** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021907 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021907.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021907.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021907.step2.timeout-reversal.json`
  - **TC-021908** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021908 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021908.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021908.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021908.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021908.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021908.step4.timeout-reversal.json`
  - **TC-021909** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021909 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021909.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021909.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021909.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021909.step3.totals.json`
  - **TC-021910** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021910 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021910.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021910.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021910.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021910.step3.totals.json`
  - **TC-021911** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021911 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021911.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021911.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021911.step2.totals.json`
  - **TC-021913** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021913 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021913.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021914** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021914 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021914.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021916** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021916 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021916.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021948** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021948 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021948.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021950** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021950 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021950.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021951** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021951 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021951.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021952** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021952 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021952.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021954** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021954 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021954.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021955** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021955 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021955.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021959** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021959 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021959.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021960** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021960 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021960.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021961** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021961 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021961.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021962** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021962 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021962.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021962.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021962.step2.reversal.json`
  - **TC-021963** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021963 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021963.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021963.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021963.step2.timeout-reversal.json`
  - **TC-021964** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021964 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021964.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021964.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021964.step2.void.json`
  - **TC-021965** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021965 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021965.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021965.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021965.step2.timeout-reversal.json`
  - **TC-021966** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021966 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021966.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021966.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021966.step2.split-tender.json`
  - **TC-021967** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021967 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021967.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021967.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021967.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021967.step3.purchase.json`
  - **TC-021968** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021968 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021968.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021968.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021968.step2.timeout-reversal.json`
  - **TC-021969** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021969 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021969.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021969.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021969.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021969.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021969.step4.timeout-reversal.json`
  - **TC-021970** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021970 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021970.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021970.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021970.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021970.step3.totals.json`
  - **TC-021971** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021971 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021971.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021971.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021971.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021971.step3.totals.json`
  - **TC-021972** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021972 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021972.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021972.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021972.step2.totals.json`
  - **TC-021974** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021974 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021974.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021975** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021975 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021975.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021977** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021977 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021977.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021851** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021851 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021851.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021853** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021853 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021853.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021854** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021854 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021854.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021855** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021855 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021855.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021857** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021857 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021857.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021858** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021858 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021858.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021862** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021862 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021862.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021863** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021863 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021863.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021864** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021864 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021864.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021865** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021865 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021865.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021866** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021866 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021866.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021867** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021867 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021867.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021868** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021868 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021868.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021868.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021868.step2.reversal.json`
  - **TC-021869** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021869 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021869.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021869.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021869.step2.timeout-reversal.json`
  - **TC-021870** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021870 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021870.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021870.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021870.step2.void.json`
  - **TC-021871** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021871 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021871.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021871.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021871.step2.timeout-reversal.json`
  - **TC-021872** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021872 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021872.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021872.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021872.step2.split-tender.json`
  - **TC-021873** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021873 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021873.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021873.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021873.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021873.step3.purchase.json`
  - **TC-021874** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021874 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021874.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021874.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021874.step2.timeout-reversal.json`
  - **TC-021875** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021875 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021875.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021875.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021875.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021875.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021875.step4.timeout-reversal.json`
  - **TC-021876** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021876 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021876.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021876.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021876.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021876.step3.totals.json`
  - **TC-021877** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021877 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021877.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021877.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021877.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021877.step3.totals.json`
  - **TC-021878** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021878 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021878.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021878.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021878.step2.totals.json`
  - **TC-021881** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021881 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021881.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021883** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021883 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021883.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021884** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021884 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021884.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021885** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021885 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021885.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021886** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe — TC-021886 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021886.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021917** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021917 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021917.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021919** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021919 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021919.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021920** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021920 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021920.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021921** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021921 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021921.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021923** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021923 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021923.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021924** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021924 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021924.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021928** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021928 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021928.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021929** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021929 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021929.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021930** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021930 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021930.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021931** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021931 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021931.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021932** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021932 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021932.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021932.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021932.step2.reversal.json`
  - **TC-021933** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021933 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021933.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021933.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021933.step2.timeout-reversal.json`
  - **TC-021934** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021934 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021934.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021934.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021934.step2.void.json`
  - **TC-021935** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021935 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021935.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021935.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021935.step2.timeout-reversal.json`
  - **TC-021936** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021936 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021936.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021936.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021936.step2.split-tender.json`
  - **TC-021937** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021937 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021937.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021937.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021937.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021937.step3.purchase.json`
  - **TC-021938** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021938 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021938.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021938.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021938.step2.timeout-reversal.json`
  - **TC-021939** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021939 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021939.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021939.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021939.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021939.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021939.step4.timeout-reversal.json`
  - **TC-021940** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021940 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021940.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021940.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021940.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021940.step3.totals.json`
  - **TC-021941** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021941 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021941.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021941.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021941.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021941.step3.totals.json`
  - **TC-021942** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021942 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021942.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021942.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021942.step2.totals.json`
  - **TC-021944** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021944 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021944.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021945** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021945 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021945.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021947** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed — TC-021947 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021947.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022039** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe — TC-022039 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022039.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022040** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe — TC-022040 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022040.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022040.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022040.step2.void-return.json`
  - **TC-022041** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe — TC-022041 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022041.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022041.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022041.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022041.step3.totals.json`
  - **TC-022042** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe — TC-022042 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022042.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022042.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022042.step2.totals.json`
  - **TC-022043** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe — TC-022043 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022043.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022049** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022049 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022049.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022050** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022050 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022050.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022050.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022050.step2.void-return.json`
  - **TC-022051** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022051 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022051.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022051.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022051.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022051.step3.totals.json`
  - **TC-022052** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022052 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022052.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022052.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022052.step2.totals.json`
  - **TC-022053** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022053 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022053.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022034** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe — TC-022034 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022034.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022035** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe — TC-022035 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022035.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022035.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022035.step2.void-return.json`
  - **TC-022036** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe — TC-022036 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022036.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022036.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022036.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022036.step3.totals.json`
  - **TC-022037** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe — TC-022037 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022037.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022037.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022037.step2.totals.json`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022044** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed — TC-022044 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022044.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022045** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed — TC-022045 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022045.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022045.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022045.step2.void-return.json`
  - **TC-022046** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed — TC-022046 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022046.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022046.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022046.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022046.step3.totals.json`
  - **TC-022047** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed — TC-022047 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022047.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022047.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022047.step2.totals.json`
  - **TC-022048** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed — TC-022048 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-022048.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-KENTUCKY-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Kentucky EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
