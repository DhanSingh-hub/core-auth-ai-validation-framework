# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-39e7881639` · Filter `full-atl105` · Selection `{"network": ["WELLS_FARGO_DIRECT"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:15:44.960684+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:15:46.452835+00:00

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
| Total scenarios / test cases | 87 / 183 |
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
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015142 |  | PASS | test_data/TD-TC-015142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015143 |  | PASS | test_data/TD-TC-015143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015144 |  | PASS | test_data/TD-TC-015144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015145 |  | PASS | test_data/TD-TC-015145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015146 |  | PASS | step 1: test_data/TD-TC-015146.step1.auth-only.json; step 2: test_data/TD-TC-015146.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015147 |  | PASS | step 1: test_data/TD-TC-015147.step1.auth-only.json; step 2: test_data/TD-TC-015147.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015148 |  | PASS | step 1: test_data/TD-TC-015148.step1.auth-only.json; step 2: test_data/TD-TC-015148.step2.completion.json; step 3: test_data/TD-TC-015148.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015149 |  | PASS | step 1: test_data/TD-TC-015149.step1.auth-only.json; step 2: test_data/TD-TC-015149.step2.completion.json; step 3: test_data/TD-TC-015149.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015150 |  | PASS | step 1: test_data/TD-TC-015150.step1.auth-only.json; step 2: test_data/TD-TC-015150.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015151 |  | PASS | step 1: test_data/TD-TC-015151.step1.auth-only.json; step 2: test_data/TD-TC-015151.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015152 |  | PASS | step 1: test_data/TD-TC-015152.step1.auth-only.json; step 2: test_data/TD-TC-015152.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015153 |  | PASS | step 1: test_data/TD-TC-015153.step1.auth-only.json; step 2: test_data/TD-TC-015153.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015154 |  | PASS | step 1: test_data/TD-TC-015154.step1.auth-only.json; step 2: test_data/TD-TC-015154.step2.cancellation.json; step 3: test_data/TD-TC-015154.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015155 |  | PASS | step 1: test_data/TD-TC-015155.step1.auth-only.json; step 2: test_data/TD-TC-015155.step2.cancellation.json; step 3: test_data/TD-TC-015155.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015156 |  | PASS | step 1: test_data/TD-TC-015156.step1.auth-only.json; step 2: test_data/TD-TC-015156.step2.completion.json; step 3: test_data/TD-TC-015156.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015157 |  | PASS | step 1: test_data/TD-TC-015157.step1.auth-only.json; step 2: test_data/TD-TC-015157.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015158 |  | PASS | step 1: test_data/TD-TC-015158.step1.auth-only.json; step 2: test_data/TD-TC-015158.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015159 |  | PASS | test_data/TD-TC-015159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015160 |  | PASS | test_data/TD-TC-015160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015161 |  | PASS | test_data/TD-TC-015161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015162 |  | PASS | test_data/TD-TC-015162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015163 |  | PASS | test_data/TD-TC-015163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015164 |  | PASS | step 1: test_data/TD-TC-015164.step1.auth-only.json; step 2: test_data/TD-TC-015164.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015165 |  | PASS | step 1: test_data/TD-TC-015165.step1.auth-only.json; step 2: test_data/TD-TC-015165.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015166 |  | PASS | step 1: test_data/TD-TC-015166.step1.auth-only.json; step 2: test_data/TD-TC-015166.step2.completion.json; step 3: test_data/TD-TC-015166.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015167 |  | PASS | step 1: test_data/TD-TC-015167.step1.auth-only.json; step 2: test_data/TD-TC-015167.step2.completion.json; step 3: test_data/TD-TC-015167.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015168 |  | PASS | step 1: test_data/TD-TC-015168.step1.auth-only.json; step 2: test_data/TD-TC-015168.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015169 |  | PASS | step 1: test_data/TD-TC-015169.step1.auth-only.json; step 2: test_data/TD-TC-015169.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015170 |  | PASS | step 1: test_data/TD-TC-015170.step1.auth-only.json; step 2: test_data/TD-TC-015170.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015171 |  | PASS | step 1: test_data/TD-TC-015171.step1.auth-only.json; step 2: test_data/TD-TC-015171.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015172 |  | PASS | step 1: test_data/TD-TC-015172.step1.auth-only.json; step 2: test_data/TD-TC-015172.step2.cancellation.json; step 3: test_data/TD-TC-015172.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015173 |  | PASS | step 1: test_data/TD-TC-015173.step1.auth-only.json; step 2: test_data/TD-TC-015173.step2.cancellation.json; step 3: test_data/TD-TC-015173.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015174 |  | PASS | step 1: test_data/TD-TC-015174.step1.auth-only.json; step 2: test_data/TD-TC-015174.step2.completion.json; step 3: test_data/TD-TC-015174.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015175 |  | PASS | step 1: test_data/TD-TC-015175.step1.auth-only.json; step 2: test_data/TD-TC-015175.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015176 |  | PASS | step 1: test_data/TD-TC-015176.step1.auth-only.json; step 2: test_data/TD-TC-015176.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015177 |  | PASS | test_data/TD-TC-015177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015214 |  | PASS | test_data/TD-TC-015214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015124 |  | PASS | test_data/TD-TC-015124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015125 |  | PASS | test_data/TD-TC-015125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015126 |  | PASS | test_data/TD-TC-015126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015127 |  | PASS | test_data/TD-TC-015127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015128 |  | PASS | step 1: test_data/TD-TC-015128.step1.auth-only.json; step 2: test_data/TD-TC-015128.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015129 |  | PASS | step 1: test_data/TD-TC-015129.step1.auth-only.json; step 2: test_data/TD-TC-015129.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015130 |  | PASS | step 1: test_data/TD-TC-015130.step1.auth-only.json; step 2: test_data/TD-TC-015130.step2.completion.json; step 3: test_data/TD-TC-015130.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015131 |  | PASS | step 1: test_data/TD-TC-015131.step1.auth-only.json; step 2: test_data/TD-TC-015131.step2.completion.json; step 3: test_data/TD-TC-015131.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015132 |  | PASS | step 1: test_data/TD-TC-015132.step1.auth-only.json; step 2: test_data/TD-TC-015132.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015133 |  | PASS | step 1: test_data/TD-TC-015133.step1.auth-only.json; step 2: test_data/TD-TC-015133.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015134 |  | PASS | step 1: test_data/TD-TC-015134.step1.auth-only.json; step 2: test_data/TD-TC-015134.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015135 |  | PASS | step 1: test_data/TD-TC-015135.step1.auth-only.json; step 2: test_data/TD-TC-015135.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015136 |  | PASS | step 1: test_data/TD-TC-015136.step1.auth-only.json; step 2: test_data/TD-TC-015136.step2.cancellation.json; step 3: test_data/TD-TC-015136.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015137 |  | PASS | step 1: test_data/TD-TC-015137.step1.auth-only.json; step 2: test_data/TD-TC-015137.step2.cancellation.json; step 3: test_data/TD-TC-015137.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015138 |  | PASS | step 1: test_data/TD-TC-015138.step1.auth-only.json; step 2: test_data/TD-TC-015138.step2.completion.json; step 3: test_data/TD-TC-015138.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015139 |  | PASS | step 1: test_data/TD-TC-015139.step1.auth-only.json; step 2: test_data/TD-TC-015139.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015140 |  | PASS | step 1: test_data/TD-TC-015140.step1.auth-only.json; step 2: test_data/TD-TC-015140.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015216 |  | PASS | test_data/TD-TC-015216.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015217 |  | PASS | test_data/TD-TC-015217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015204 |  | PASS | test_data/TD-TC-015204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015205 |  | PASS | test_data/TD-TC-015205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015206 |  | PASS | test_data/TD-TC-015206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015207 |  | PASS | step 1: test_data/TD-TC-015207.step1.balance-inquiry.json; step 2: test_data/TD-TC-015207.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015208 |  | PASS | test_data/TD-TC-015208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015209 |  | PASS | test_data/TD-TC-015209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015210 |  | PASS | test_data/TD-TC-015210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015211 |  | PASS | test_data/TD-TC-015211.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015212 |  | PASS | step 1: test_data/TD-TC-015212.step1.balance-inquiry.json; step 2: test_data/TD-TC-015212.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015213 |  | PASS | test_data/TD-TC-015213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-015199 |  | PASS | test_data/TD-TC-015199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-015200 |  | PASS | test_data/TD-TC-015200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-015201 |  | PASS | test_data/TD-TC-015201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-015202 |  | PASS | step 1: test_data/TD-TC-015202.step1.balance-inquiry.json; step 2: test_data/TD-TC-015202.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015045 |  | PASS | test_data/TD-TC-015045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015046 |  | PASS | test_data/TD-TC-015046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015047 |  | PASS | test_data/TD-TC-015047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015049 |  | PASS | test_data/TD-TC-015049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015050 |  | PASS | test_data/TD-TC-015050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015051 |  | PASS | test_data/TD-TC-015051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015052 |  | PASS | test_data/TD-TC-015052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015053 |  | PASS | test_data/TD-TC-015053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015055 |  | PASS | test_data/TD-TC-015055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015056 |  | PASS | test_data/TD-TC-015056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015063 |  | PASS | test_data/TD-TC-015063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015064 |  | PASS | test_data/TD-TC-015064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015065 |  | PASS | test_data/TD-TC-015065.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015066 |  | PASS | test_data/TD-TC-015066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015067 |  | PASS | step 1: test_data/TD-TC-015067.step1.purchase.json; step 2: test_data/TD-TC-015067.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015068 |  | PASS | step 1: test_data/TD-TC-015068.step1.purchase.json; step 2: test_data/TD-TC-015068.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015069 |  | PASS | step 1: test_data/TD-TC-015069.step1.purchase.json; step 2: test_data/TD-TC-015069.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015070 |  | PASS | step 1: test_data/TD-TC-015070.step1.purchase.json; step 2: test_data/TD-TC-015070.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015071 |  | PASS | step 1: test_data/TD-TC-015071.step1.purchase.json; step 2: test_data/TD-TC-015071.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015072 |  | PASS | step 1: test_data/TD-TC-015072.step1.purchase.json; step 2: test_data/TD-TC-015072.step2.timeout-reversal.json; step 3: test_data/TD-TC-015072.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015073 |  | PASS | step 1: test_data/TD-TC-015073.step1.purchase.json; step 2: test_data/TD-TC-015073.step2.timeout-reversal.json; step 3: test_data/TD-TC-015073.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015074 |  | PASS | step 1: test_data/TD-TC-015074.step1.purchase.json; step 2: test_data/TD-TC-015074.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015075 |  | PASS | step 1: test_data/TD-TC-015075.step1.purchase.json; step 2: test_data/TD-TC-015075.step2.timeout-reversal.json; step 3: test_data/TD-TC-015075.step3.timeout-reversal.json; step 4: test_data/TD-TC-015075.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015076 |  | PASS | step 1: test_data/TD-TC-015076.step1.purchase.json; step 2: test_data/TD-TC-015076.step2.reversal.json; step 3: test_data/TD-TC-015076.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015077 |  | PASS | step 1: test_data/TD-TC-015077.step1.purchase.json; step 2: test_data/TD-TC-015077.step2.timeout-reversal.json; step 3: test_data/TD-TC-015077.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015078 |  | PASS | step 1: test_data/TD-TC-015078.step1.purchase.json; step 2: test_data/TD-TC-015078.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015080 |  | PASS | test_data/TD-TC-015080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015081 |  | PASS | test_data/TD-TC-015081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015083 |  | PASS | test_data/TD-TC-015083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015084 |  | PASS | test_data/TD-TC-015084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015085 |  | PASS | test_data/TD-TC-015085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015086 |  | PASS | test_data/TD-TC-015086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015088 |  | PASS | test_data/TD-TC-015088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015089 |  | PASS | test_data/TD-TC-015089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015090 |  | PASS | test_data/TD-TC-015090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015091 |  | PASS | test_data/TD-TC-015091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015092 |  | PASS | test_data/TD-TC-015092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015094 |  | PASS | test_data/TD-TC-015094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015095 |  | PASS | test_data/TD-TC-015095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015102 |  | PASS | test_data/TD-TC-015102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015103 |  | PASS | test_data/TD-TC-015103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015104 |  | PASS | test_data/TD-TC-015104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015105 |  | PASS | test_data/TD-TC-015105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015106 |  | PASS | test_data/TD-TC-015106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015107 |  | PASS | step 1: test_data/TD-TC-015107.step1.purchase.json; step 2: test_data/TD-TC-015107.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015108 |  | PASS | step 1: test_data/TD-TC-015108.step1.purchase.json; step 2: test_data/TD-TC-015108.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015109 |  | PASS | step 1: test_data/TD-TC-015109.step1.purchase.json; step 2: test_data/TD-TC-015109.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015110 |  | PASS | step 1: test_data/TD-TC-015110.step1.purchase.json; step 2: test_data/TD-TC-015110.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015111 |  | PASS | step 1: test_data/TD-TC-015111.step1.purchase.json; step 2: test_data/TD-TC-015111.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015112 |  | PASS | step 1: test_data/TD-TC-015112.step1.purchase.json; step 2: test_data/TD-TC-015112.step2.timeout-reversal.json; step 3: test_data/TD-TC-015112.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015113 |  | PASS | step 1: test_data/TD-TC-015113.step1.purchase.json; step 2: test_data/TD-TC-015113.step2.timeout-reversal.json; step 3: test_data/TD-TC-015113.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015114 |  | PASS | step 1: test_data/TD-TC-015114.step1.purchase.json; step 2: test_data/TD-TC-015114.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015115 |  | PASS | step 1: test_data/TD-TC-015115.step1.purchase.json; step 2: test_data/TD-TC-015115.step2.timeout-reversal.json; step 3: test_data/TD-TC-015115.step3.timeout-reversal.json; step 4: test_data/TD-TC-015115.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015116 |  | PASS | step 1: test_data/TD-TC-015116.step1.purchase.json; step 2: test_data/TD-TC-015116.step2.reversal.json; step 3: test_data/TD-TC-015116.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015117 |  | PASS | step 1: test_data/TD-TC-015117.step1.purchase.json; step 2: test_data/TD-TC-015117.step2.timeout-reversal.json; step 3: test_data/TD-TC-015117.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015118 |  | PASS | step 1: test_data/TD-TC-015118.step1.purchase.json; step 2: test_data/TD-TC-015118.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015120 |  | PASS | test_data/TD-TC-015120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015121 |  | PASS | test_data/TD-TC-015121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015123 |  | PASS | test_data/TD-TC-015123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015000 |  | PASS | test_data/TD-TC-015000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015001 |  | PASS | test_data/TD-TC-015001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015002 |  | PASS | test_data/TD-TC-015002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015004 |  | PASS | test_data/TD-TC-015004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015005 |  | PASS | test_data/TD-TC-015005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015006 |  | PASS | test_data/TD-TC-015006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015007 |  | PASS | test_data/TD-TC-015007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015008 |  | PASS | test_data/TD-TC-015008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015010 |  | PASS | test_data/TD-TC-015010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015011 |  | PASS | test_data/TD-TC-015011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015018 |  | PASS | test_data/TD-TC-015018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015019 |  | PASS | test_data/TD-TC-015019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015020 |  | PASS | test_data/TD-TC-015020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015021 |  | PASS | test_data/TD-TC-015021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015022 |  | PASS | test_data/TD-TC-015022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015023 |  | PASS | test_data/TD-TC-015023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015024 |  | PASS | test_data/TD-TC-015024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015025 |  | PASS | step 1: test_data/TD-TC-015025.step1.purchase.json; step 2: test_data/TD-TC-015025.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015026 |  | PASS | step 1: test_data/TD-TC-015026.step1.purchase.json; step 2: test_data/TD-TC-015026.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015027 |  | PASS | step 1: test_data/TD-TC-015027.step1.purchase.json; step 2: test_data/TD-TC-015027.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015028 |  | PASS | step 1: test_data/TD-TC-015028.step1.purchase.json; step 2: test_data/TD-TC-015028.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015029 |  | PASS | step 1: test_data/TD-TC-015029.step1.purchase.json; step 2: test_data/TD-TC-015029.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015030 |  | PASS | step 1: test_data/TD-TC-015030.step1.purchase.json; step 2: test_data/TD-TC-015030.step2.timeout-reversal.json; step 3: test_data/TD-TC-015030.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015031 |  | PASS | step 1: test_data/TD-TC-015031.step1.purchase.json; step 2: test_data/TD-TC-015031.step2.timeout-reversal.json; step 3: test_data/TD-TC-015031.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015032 |  | PASS | step 1: test_data/TD-TC-015032.step1.purchase.json; step 2: test_data/TD-TC-015032.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015033 |  | PASS | step 1: test_data/TD-TC-015033.step1.purchase.json; step 2: test_data/TD-TC-015033.step2.timeout-reversal.json; step 3: test_data/TD-TC-015033.step3.timeout-reversal.json; step 4: test_data/TD-TC-015033.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015034 |  | PASS | step 1: test_data/TD-TC-015034.step1.purchase.json; step 2: test_data/TD-TC-015034.step2.reversal.json; step 3: test_data/TD-TC-015034.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015035 |  | PASS | step 1: test_data/TD-TC-015035.step1.purchase.json; step 2: test_data/TD-TC-015035.step2.timeout-reversal.json; step 3: test_data/TD-TC-015035.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015036 |  | PASS | step 1: test_data/TD-TC-015036.step1.purchase.json; step 2: test_data/TD-TC-015036.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015039 |  | PASS | test_data/TD-TC-015039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015041 |  | PASS | test_data/TD-TC-015041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015042 |  | PASS | test_data/TD-TC-015042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015043 |  | PASS | test_data/TD-TC-015043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015044 |  | PASS | test_data/TD-TC-015044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015185 |  | PASS | test_data/TD-TC-015185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015186 |  | PASS | test_data/TD-TC-015186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015187 |  | PASS | test_data/TD-TC-015187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015188 |  | PASS | step 1: test_data/TD-TC-015188.step1.return.json; step 2: test_data/TD-TC-015188.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015189 |  | PASS | step 1: test_data/TD-TC-015189.step1.return.json; step 2: test_data/TD-TC-015189.step2.void-return.json; step 3: test_data/TD-TC-015189.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015190 |  | PASS | step 1: test_data/TD-TC-015190.step1.return.json; step 2: test_data/TD-TC-015190.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015191 |  | PASS | test_data/TD-TC-015191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015192 |  | PASS | test_data/TD-TC-015192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015193 |  | PASS | test_data/TD-TC-015193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015194 |  | PASS | test_data/TD-TC-015194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015195 |  | PASS | step 1: test_data/TD-TC-015195.step1.return.json; step 2: test_data/TD-TC-015195.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015196 |  | PASS | step 1: test_data/TD-TC-015196.step1.return.json; step 2: test_data/TD-TC-015196.step2.void-return.json; step 3: test_data/TD-TC-015196.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015197 |  | PASS | step 1: test_data/TD-TC-015197.step1.return.json; step 2: test_data/TD-TC-015197.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015198 |  | PASS | test_data/TD-TC-015198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015178 |  | PASS | test_data/TD-TC-015178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015179 |  | PASS | test_data/TD-TC-015179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015180 |  | PASS | test_data/TD-TC-015180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015181 |  | PASS | step 1: test_data/TD-TC-015181.step1.return.json; step 2: test_data/TD-TC-015181.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015182 |  | PASS | step 1: test_data/TD-TC-015182.step1.return.json; step 2: test_data/TD-TC-015182.step2.void-return.json; step 3: test_data/TD-TC-015182.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015183 |  | PASS | step 1: test_data/TD-TC-015183.step1.return.json; step 2: test_data/TD-TC-015183.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A79A4A97 | BUYPASS ATL105 Wells Fargo Direct Debit | TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-A79A4A97 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Wells Fargo Direct Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015142** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015142.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015143** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015143.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015144** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015144.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015145** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015145.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015146** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015146.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015146.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015146.step2.cancellation.json`
  - **TC-015147** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015147.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015147.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015147.step2.completion.json`
  - **TC-015148** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015148.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015148.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015148.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015148.step3.reversal.json`
  - **TC-015149** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015149.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015149.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015149.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015149.step3.timeout-reversal.json`
  - **TC-015150** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015150.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015150.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015150.step2.completion.json`
  - **TC-015151** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015151.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015151.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015151.step2.completion.json`
  - **TC-015152** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015152.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015152.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015152.step2.cancellation.json`
  - **TC-015153** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015153.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015153.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015153.step2.split-tender.json`
  - **TC-015154** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015154.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015154.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015154.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015154.step3.cancellation.json`
  - **TC-015155** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015155.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015155.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015155.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015155.step3.totals.json`
  - **TC-015156** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015156.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015156.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015156.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015156.step3.totals.json`
  - **TC-015157** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015157.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015157.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015157.step2.totals.json`
  - **TC-015158** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015158.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015158.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015158.step2.completion.json`
  - **TC-015159** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-015159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015159.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015160** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015160.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015161** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015161.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015162** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015163** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015163.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015164** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015164.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015164.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015164.step2.cancellation.json`
  - **TC-015165** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015165.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015165.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015165.step2.completion.json`
  - **TC-015166** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015166.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015166.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015166.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015166.step3.reversal.json`
  - **TC-015167** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015167.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015167.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015167.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015167.step3.timeout-reversal.json`
  - **TC-015168** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015168.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015168.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015168.step2.completion.json`
  - **TC-015169** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015169.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015169.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015169.step2.completion.json`
  - **TC-015170** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015170.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015170.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015170.step2.cancellation.json`
  - **TC-015171** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015171.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015171.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015171.step2.split-tender.json`
  - **TC-015172** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015172.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015172.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015172.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015172.step3.cancellation.json`
  - **TC-015173** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015173.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015173.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015173.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015173.step3.totals.json`
  - **TC-015174** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015174.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015174.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015174.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015174.step3.totals.json`
  - **TC-015175** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015175.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015175.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015175.step2.totals.json`
  - **TC-015176** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015176.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015176.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015176.step2.completion.json`
  - **TC-015177** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015177.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015214** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-015214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015214.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015124** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015124.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015125** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015125.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015126** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015126.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015127** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015127.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015128** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015128.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015128.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015128.step2.cancellation.json`
  - **TC-015129** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015129.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015129.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015129.step2.completion.json`
  - **TC-015130** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015130.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015130.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015130.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015130.step3.reversal.json`
  - **TC-015131** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015131.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015131.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015131.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015131.step3.timeout-reversal.json`
  - **TC-015132** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015132.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015132.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015132.step2.completion.json`
  - **TC-015133** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015133.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015133.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015133.step2.completion.json`
  - **TC-015134** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015134.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015134.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015134.step2.cancellation.json`
  - **TC-015135** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015135.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015135.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015135.step2.split-tender.json`
  - **TC-015136** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015136.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015136.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015136.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015136.step3.cancellation.json`
  - **TC-015137** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015137.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015137.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015137.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015137.step3.totals.json`
  - **TC-015138** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015138.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015138.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015138.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015138.step3.totals.json`
  - **TC-015139** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015139.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015139.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015139.step2.totals.json`
  - **TC-015140** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015140.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015140.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015140.step2.completion.json`
  - **TC-015216** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015216.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-015217** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe — TC-015217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015217.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015204** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-015204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015204.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015205** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-015205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015205.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015206** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-015206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015206.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015207** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-015207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015207.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015207.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015207.step2.totals.json`
  - **TC-015208** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-015208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015208.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015209** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-015209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015209.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015210** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-015210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015210.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015211** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-015211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015211.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015212** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-015212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015212.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015212.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015212.step2.totals.json`
  - **TC-015213** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-015213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015213.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015199** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe — TC-015199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015199.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015200** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe — TC-015200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015200.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015201** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe — TC-015201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015201.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015202** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe — TC-015202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015202.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015202.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015202.step2.totals.json`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015045** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015045.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015046** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015046.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015047** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015047.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015049** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015049.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015050** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015050.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015051** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015051.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015052** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015052.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015053** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015053.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015055** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015055.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015056** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015056.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015063** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015063.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015064** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015064.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015065** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015065.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015066** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015066.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015067** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015067.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015067.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015067.step2.reversal.json`
  - **TC-015068** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015068.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015068.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015068.step2.timeout-reversal.json`
  - **TC-015069** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015069.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015069.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015069.step2.void.json`
  - **TC-015070** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015070.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015070.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015070.step2.timeout-reversal.json`
  - **TC-015071** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015071.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015071.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015071.step2.split-tender.json`
  - **TC-015072** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015072.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015072.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015072.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015072.step3.timeout-reversal.json`
  - **TC-015073** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015073.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015073.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015073.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015073.step3.purchase.json`
  - **TC-015074** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015074.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015074.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015074.step2.timeout-reversal.json`
  - **TC-015075** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015075.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015075.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015075.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015075.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015075.step4.timeout-reversal.json`
  - **TC-015076** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015076.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015076.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015076.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015076.step3.totals.json`
  - **TC-015077** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015077.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015077.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015077.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015077.step3.totals.json`
  - **TC-015078** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015078.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015078.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015078.step2.totals.json`
  - **TC-015080** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015080.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015081** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015081.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015083** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015083.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015084** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015084.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015085** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015085.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015086** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015086.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015088** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015088.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015089** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015089.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015090** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015090.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015091** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015091.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015092** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015092.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015094** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015094.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015095** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015095.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015102** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015102.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015103** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015103.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015104** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015104.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015105** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015105.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015106** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015106.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015107** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015107.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015107.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015107.step2.reversal.json`
  - **TC-015108** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015108.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015108.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015108.step2.timeout-reversal.json`
  - **TC-015109** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015109.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015109.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015109.step2.void.json`
  - **TC-015110** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015110.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015110.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015110.step2.timeout-reversal.json`
  - **TC-015111** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015111.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015111.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015111.step2.split-tender.json`
  - **TC-015112** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015112.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015112.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015112.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015112.step3.timeout-reversal.json`
  - **TC-015113** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015113.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015113.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015113.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015113.step3.purchase.json`
  - **TC-015114** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015114.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015114.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015114.step2.timeout-reversal.json`
  - **TC-015115** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015115.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015115.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015115.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015115.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015115.step4.timeout-reversal.json`
  - **TC-015116** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015116.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015116.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015116.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015116.step3.totals.json`
  - **TC-015117** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015117.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015117.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015117.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015117.step3.totals.json`
  - **TC-015118** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015118.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015118.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015118.step2.totals.json`
  - **TC-015120** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015120.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015121** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015121.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015123** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015123.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015000** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015000.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015001** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015001.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015002** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015002.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015004** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015004.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015005** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015005.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015006** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015006.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015007** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015007.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015008** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015008.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015010** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015010.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015011** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015011.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015018** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015018.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015019** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015019.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015020** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015020.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015021** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015021.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015022** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015022.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015023** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015023.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015024** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015024.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015025** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015025.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015025.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015025.step2.reversal.json`
  - **TC-015026** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015026.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015026.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015026.step2.timeout-reversal.json`
  - **TC-015027** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015027.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015027.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015027.step2.void.json`
  - **TC-015028** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015028.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015028.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015028.step2.timeout-reversal.json`
  - **TC-015029** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015029.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015029.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015029.step2.split-tender.json`
  - **TC-015030** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015030.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015030.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015030.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015030.step3.timeout-reversal.json`
  - **TC-015031** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015031.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015031.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015031.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015031.step3.purchase.json`
  - **TC-015032** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015032.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015032.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015032.step2.timeout-reversal.json`
  - **TC-015033** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015033.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015033.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015033.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015033.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015033.step4.timeout-reversal.json`
  - **TC-015034** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015034.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015034.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015034.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015034.step3.totals.json`
  - **TC-015035** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015035.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015035.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015035.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015035.step3.totals.json`
  - **TC-015036** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015036.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015036.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015036.step2.totals.json`
  - **TC-015039** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015039.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015041** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015041.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015042** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015042.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015043** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015043.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015044** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe — TC-015044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015044.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015185** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015185.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015186** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015186.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015187** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015187.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015188** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015188.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015188.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015188.step2.void-return.json`
  - **TC-015189** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015189.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015189.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015189.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015189.step3.totals.json`
  - **TC-015190** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015190.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015190.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015190.step2.totals.json`
  - **TC-015191** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-015191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015191.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015192** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015192.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015193** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015193.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015194** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015194.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015195** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015195.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015195.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015195.step2.void-return.json`
  - **TC-015196** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015196.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015196.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015196.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015196.step3.totals.json`
  - **TC-015197** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015197.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015197.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015197.step2.totals.json`
  - **TC-015198** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-015198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015198.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015178** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe — TC-015178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015178.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015179** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe — TC-015179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015179.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015180** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe — TC-015180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015180.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015181** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe — TC-015181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015181.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015181.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015181.step2.void-return.json`
  - **TC-015182** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe — TC-015182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015182.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015182.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015182.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015182.step3.totals.json`
  - **TC-015183** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe — TC-015183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015183.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015183.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015183.step2.totals.json`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
