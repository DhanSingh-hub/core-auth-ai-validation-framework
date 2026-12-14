# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-9605da2653` · Filter `full-atl105` · Selection `{"network": ["WELLS_FARGO_PAYPOINT"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:22:02.233363+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:22:04.117746+00:00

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
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014257 |  | PASS | test_data/TD-TC-014257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014258 |  | PASS | test_data/TD-TC-014258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014259 |  | PASS | test_data/TD-TC-014259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014260 |  | PASS | test_data/TD-TC-014260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014261 |  | PASS | step 1: test_data/TD-TC-014261.step1.auth-only.json; step 2: test_data/TD-TC-014261.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014262 |  | PASS | step 1: test_data/TD-TC-014262.step1.auth-only.json; step 2: test_data/TD-TC-014262.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014263 |  | PASS | step 1: test_data/TD-TC-014263.step1.auth-only.json; step 2: test_data/TD-TC-014263.step2.completion.json; step 3: test_data/TD-TC-014263.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014264 |  | PASS | step 1: test_data/TD-TC-014264.step1.auth-only.json; step 2: test_data/TD-TC-014264.step2.completion.json; step 3: test_data/TD-TC-014264.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014265 |  | PASS | step 1: test_data/TD-TC-014265.step1.auth-only.json; step 2: test_data/TD-TC-014265.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014266 |  | PASS | step 1: test_data/TD-TC-014266.step1.auth-only.json; step 2: test_data/TD-TC-014266.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014267 |  | PASS | step 1: test_data/TD-TC-014267.step1.auth-only.json; step 2: test_data/TD-TC-014267.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014268 |  | PASS | step 1: test_data/TD-TC-014268.step1.auth-only.json; step 2: test_data/TD-TC-014268.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014269 |  | PASS | step 1: test_data/TD-TC-014269.step1.auth-only.json; step 2: test_data/TD-TC-014269.step2.cancellation.json; step 3: test_data/TD-TC-014269.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014270 |  | PASS | step 1: test_data/TD-TC-014270.step1.auth-only.json; step 2: test_data/TD-TC-014270.step2.cancellation.json; step 3: test_data/TD-TC-014270.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014271 |  | PASS | step 1: test_data/TD-TC-014271.step1.auth-only.json; step 2: test_data/TD-TC-014271.step2.completion.json; step 3: test_data/TD-TC-014271.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014272 |  | PASS | step 1: test_data/TD-TC-014272.step1.auth-only.json; step 2: test_data/TD-TC-014272.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014273 |  | PASS | step 1: test_data/TD-TC-014273.step1.auth-only.json; step 2: test_data/TD-TC-014273.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014274 |  | PASS | test_data/TD-TC-014274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014275 |  | PASS | test_data/TD-TC-014275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014276 |  | PASS | test_data/TD-TC-014276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014277 |  | PASS | test_data/TD-TC-014277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014278 |  | PASS | test_data/TD-TC-014278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014279 |  | PASS | step 1: test_data/TD-TC-014279.step1.auth-only.json; step 2: test_data/TD-TC-014279.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014280 |  | PASS | step 1: test_data/TD-TC-014280.step1.auth-only.json; step 2: test_data/TD-TC-014280.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014281 |  | PASS | step 1: test_data/TD-TC-014281.step1.auth-only.json; step 2: test_data/TD-TC-014281.step2.completion.json; step 3: test_data/TD-TC-014281.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014282 |  | PASS | step 1: test_data/TD-TC-014282.step1.auth-only.json; step 2: test_data/TD-TC-014282.step2.completion.json; step 3: test_data/TD-TC-014282.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014283 |  | PASS | step 1: test_data/TD-TC-014283.step1.auth-only.json; step 2: test_data/TD-TC-014283.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014284 |  | PASS | step 1: test_data/TD-TC-014284.step1.auth-only.json; step 2: test_data/TD-TC-014284.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014285 |  | PASS | step 1: test_data/TD-TC-014285.step1.auth-only.json; step 2: test_data/TD-TC-014285.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014286 |  | PASS | step 1: test_data/TD-TC-014286.step1.auth-only.json; step 2: test_data/TD-TC-014286.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014287 |  | PASS | step 1: test_data/TD-TC-014287.step1.auth-only.json; step 2: test_data/TD-TC-014287.step2.cancellation.json; step 3: test_data/TD-TC-014287.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014288 |  | PASS | step 1: test_data/TD-TC-014288.step1.auth-only.json; step 2: test_data/TD-TC-014288.step2.cancellation.json; step 3: test_data/TD-TC-014288.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014289 |  | PASS | step 1: test_data/TD-TC-014289.step1.auth-only.json; step 2: test_data/TD-TC-014289.step2.completion.json; step 3: test_data/TD-TC-014289.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014290 |  | PASS | step 1: test_data/TD-TC-014290.step1.auth-only.json; step 2: test_data/TD-TC-014290.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014291 |  | PASS | step 1: test_data/TD-TC-014291.step1.auth-only.json; step 2: test_data/TD-TC-014291.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014292 |  | PASS | test_data/TD-TC-014292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014329 |  | PASS | test_data/TD-TC-014329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014239 |  | PASS | test_data/TD-TC-014239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014240 |  | PASS | test_data/TD-TC-014240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014241 |  | PASS | test_data/TD-TC-014241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014242 |  | PASS | test_data/TD-TC-014242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014243 |  | PASS | step 1: test_data/TD-TC-014243.step1.auth-only.json; step 2: test_data/TD-TC-014243.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014244 |  | PASS | step 1: test_data/TD-TC-014244.step1.auth-only.json; step 2: test_data/TD-TC-014244.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014245 |  | PASS | step 1: test_data/TD-TC-014245.step1.auth-only.json; step 2: test_data/TD-TC-014245.step2.completion.json; step 3: test_data/TD-TC-014245.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014246 |  | PASS | step 1: test_data/TD-TC-014246.step1.auth-only.json; step 2: test_data/TD-TC-014246.step2.completion.json; step 3: test_data/TD-TC-014246.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014247 |  | PASS | step 1: test_data/TD-TC-014247.step1.auth-only.json; step 2: test_data/TD-TC-014247.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014248 |  | PASS | step 1: test_data/TD-TC-014248.step1.auth-only.json; step 2: test_data/TD-TC-014248.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014249 |  | PASS | step 1: test_data/TD-TC-014249.step1.auth-only.json; step 2: test_data/TD-TC-014249.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014250 |  | PASS | step 1: test_data/TD-TC-014250.step1.auth-only.json; step 2: test_data/TD-TC-014250.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014251 |  | PASS | step 1: test_data/TD-TC-014251.step1.auth-only.json; step 2: test_data/TD-TC-014251.step2.cancellation.json; step 3: test_data/TD-TC-014251.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014252 |  | PASS | step 1: test_data/TD-TC-014252.step1.auth-only.json; step 2: test_data/TD-TC-014252.step2.cancellation.json; step 3: test_data/TD-TC-014252.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014253 |  | PASS | step 1: test_data/TD-TC-014253.step1.auth-only.json; step 2: test_data/TD-TC-014253.step2.completion.json; step 3: test_data/TD-TC-014253.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014254 |  | PASS | step 1: test_data/TD-TC-014254.step1.auth-only.json; step 2: test_data/TD-TC-014254.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014255 |  | PASS | step 1: test_data/TD-TC-014255.step1.auth-only.json; step 2: test_data/TD-TC-014255.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014331 |  | PASS | test_data/TD-TC-014331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014332 |  | PASS | test_data/TD-TC-014332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014319 |  | PASS | test_data/TD-TC-014319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014320 |  | PASS | test_data/TD-TC-014320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014321 |  | PASS | test_data/TD-TC-014321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014322 |  | PASS | step 1: test_data/TD-TC-014322.step1.balance-inquiry.json; step 2: test_data/TD-TC-014322.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014323 |  | PASS | test_data/TD-TC-014323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014324 |  | PASS | test_data/TD-TC-014324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014325 |  | PASS | test_data/TD-TC-014325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014326 |  | PASS | test_data/TD-TC-014326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014327 |  | PASS | step 1: test_data/TD-TC-014327.step1.balance-inquiry.json; step 2: test_data/TD-TC-014327.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014328 |  | PASS | test_data/TD-TC-014328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014314 |  | PASS | test_data/TD-TC-014314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014315 |  | PASS | test_data/TD-TC-014315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014316 |  | PASS | test_data/TD-TC-014316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014317 |  | PASS | step 1: test_data/TD-TC-014317.step1.balance-inquiry.json; step 2: test_data/TD-TC-014317.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014160 |  | PASS | test_data/TD-TC-014160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014161 |  | PASS | test_data/TD-TC-014161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014162 |  | PASS | test_data/TD-TC-014162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014164 |  | PASS | test_data/TD-TC-014164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014165 |  | PASS | test_data/TD-TC-014165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014166 |  | PASS | test_data/TD-TC-014166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014167 |  | PASS | test_data/TD-TC-014167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014168 |  | PASS | test_data/TD-TC-014168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014170 |  | PASS | test_data/TD-TC-014170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014171 |  | PASS | test_data/TD-TC-014171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014178 |  | PASS | test_data/TD-TC-014178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014179 |  | PASS | test_data/TD-TC-014179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014180 |  | PASS | test_data/TD-TC-014180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014181 |  | PASS | test_data/TD-TC-014181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014182 |  | PASS | step 1: test_data/TD-TC-014182.step1.purchase.json; step 2: test_data/TD-TC-014182.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014183 |  | PASS | step 1: test_data/TD-TC-014183.step1.purchase.json; step 2: test_data/TD-TC-014183.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014184 |  | PASS | step 1: test_data/TD-TC-014184.step1.purchase.json; step 2: test_data/TD-TC-014184.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014185 |  | PASS | step 1: test_data/TD-TC-014185.step1.purchase.json; step 2: test_data/TD-TC-014185.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014186 |  | PASS | step 1: test_data/TD-TC-014186.step1.purchase.json; step 2: test_data/TD-TC-014186.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014187 |  | PASS | step 1: test_data/TD-TC-014187.step1.purchase.json; step 2: test_data/TD-TC-014187.step2.timeout-reversal.json; step 3: test_data/TD-TC-014187.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014188 |  | PASS | step 1: test_data/TD-TC-014188.step1.purchase.json; step 2: test_data/TD-TC-014188.step2.timeout-reversal.json; step 3: test_data/TD-TC-014188.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014189 |  | PASS | step 1: test_data/TD-TC-014189.step1.purchase.json; step 2: test_data/TD-TC-014189.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014190 |  | PASS | step 1: test_data/TD-TC-014190.step1.purchase.json; step 2: test_data/TD-TC-014190.step2.timeout-reversal.json; step 3: test_data/TD-TC-014190.step3.timeout-reversal.json; step 4: test_data/TD-TC-014190.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014191 |  | PASS | step 1: test_data/TD-TC-014191.step1.purchase.json; step 2: test_data/TD-TC-014191.step2.reversal.json; step 3: test_data/TD-TC-014191.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014192 |  | PASS | step 1: test_data/TD-TC-014192.step1.purchase.json; step 2: test_data/TD-TC-014192.step2.timeout-reversal.json; step 3: test_data/TD-TC-014192.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014193 |  | PASS | step 1: test_data/TD-TC-014193.step1.purchase.json; step 2: test_data/TD-TC-014193.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014195 |  | PASS | test_data/TD-TC-014195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014196 |  | PASS | test_data/TD-TC-014196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014198 |  | PASS | test_data/TD-TC-014198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014199 |  | PASS | test_data/TD-TC-014199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014200 |  | PASS | test_data/TD-TC-014200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014201 |  | PASS | test_data/TD-TC-014201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014203 |  | PASS | test_data/TD-TC-014203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014204 |  | PASS | test_data/TD-TC-014204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014205 |  | PASS | test_data/TD-TC-014205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014206 |  | PASS | test_data/TD-TC-014206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014207 |  | PASS | test_data/TD-TC-014207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014209 |  | PASS | test_data/TD-TC-014209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014210 |  | PASS | test_data/TD-TC-014210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014217 |  | PASS | test_data/TD-TC-014217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014218 |  | PASS | test_data/TD-TC-014218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014219 |  | PASS | test_data/TD-TC-014219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014220 |  | PASS | test_data/TD-TC-014220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014221 |  | PASS | test_data/TD-TC-014221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014222 |  | PASS | step 1: test_data/TD-TC-014222.step1.purchase.json; step 2: test_data/TD-TC-014222.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014223 |  | PASS | step 1: test_data/TD-TC-014223.step1.purchase.json; step 2: test_data/TD-TC-014223.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014224 |  | PASS | step 1: test_data/TD-TC-014224.step1.purchase.json; step 2: test_data/TD-TC-014224.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014225 |  | PASS | step 1: test_data/TD-TC-014225.step1.purchase.json; step 2: test_data/TD-TC-014225.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014226 |  | PASS | step 1: test_data/TD-TC-014226.step1.purchase.json; step 2: test_data/TD-TC-014226.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014227 |  | PASS | step 1: test_data/TD-TC-014227.step1.purchase.json; step 2: test_data/TD-TC-014227.step2.timeout-reversal.json; step 3: test_data/TD-TC-014227.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014228 |  | PASS | step 1: test_data/TD-TC-014228.step1.purchase.json; step 2: test_data/TD-TC-014228.step2.timeout-reversal.json; step 3: test_data/TD-TC-014228.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014229 |  | PASS | step 1: test_data/TD-TC-014229.step1.purchase.json; step 2: test_data/TD-TC-014229.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014230 |  | PASS | step 1: test_data/TD-TC-014230.step1.purchase.json; step 2: test_data/TD-TC-014230.step2.timeout-reversal.json; step 3: test_data/TD-TC-014230.step3.timeout-reversal.json; step 4: test_data/TD-TC-014230.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014231 |  | PASS | step 1: test_data/TD-TC-014231.step1.purchase.json; step 2: test_data/TD-TC-014231.step2.reversal.json; step 3: test_data/TD-TC-014231.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014232 |  | PASS | step 1: test_data/TD-TC-014232.step1.purchase.json; step 2: test_data/TD-TC-014232.step2.timeout-reversal.json; step 3: test_data/TD-TC-014232.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014233 |  | PASS | step 1: test_data/TD-TC-014233.step1.purchase.json; step 2: test_data/TD-TC-014233.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014235 |  | PASS | test_data/TD-TC-014235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014236 |  | PASS | test_data/TD-TC-014236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014238 |  | PASS | test_data/TD-TC-014238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014115 |  | PASS | test_data/TD-TC-014115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014116 |  | PASS | test_data/TD-TC-014116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014117 |  | PASS | test_data/TD-TC-014117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014119 |  | PASS | test_data/TD-TC-014119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014120 |  | PASS | test_data/TD-TC-014120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014121 |  | PASS | test_data/TD-TC-014121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014122 |  | PASS | test_data/TD-TC-014122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014123 |  | PASS | test_data/TD-TC-014123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014125 |  | PASS | test_data/TD-TC-014125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014126 |  | PASS | test_data/TD-TC-014126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014133 |  | PASS | test_data/TD-TC-014133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014134 |  | PASS | test_data/TD-TC-014134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014135 |  | PASS | test_data/TD-TC-014135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014136 |  | PASS | test_data/TD-TC-014136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014137 |  | PASS | test_data/TD-TC-014137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014138 |  | PASS | test_data/TD-TC-014138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014139 |  | PASS | test_data/TD-TC-014139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014140 |  | PASS | step 1: test_data/TD-TC-014140.step1.purchase.json; step 2: test_data/TD-TC-014140.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014141 |  | PASS | step 1: test_data/TD-TC-014141.step1.purchase.json; step 2: test_data/TD-TC-014141.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014142 |  | PASS | step 1: test_data/TD-TC-014142.step1.purchase.json; step 2: test_data/TD-TC-014142.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014143 |  | PASS | step 1: test_data/TD-TC-014143.step1.purchase.json; step 2: test_data/TD-TC-014143.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014144 |  | PASS | step 1: test_data/TD-TC-014144.step1.purchase.json; step 2: test_data/TD-TC-014144.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014145 |  | PASS | step 1: test_data/TD-TC-014145.step1.purchase.json; step 2: test_data/TD-TC-014145.step2.timeout-reversal.json; step 3: test_data/TD-TC-014145.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014146 |  | PASS | step 1: test_data/TD-TC-014146.step1.purchase.json; step 2: test_data/TD-TC-014146.step2.timeout-reversal.json; step 3: test_data/TD-TC-014146.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014147 |  | PASS | step 1: test_data/TD-TC-014147.step1.purchase.json; step 2: test_data/TD-TC-014147.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014148 |  | PASS | step 1: test_data/TD-TC-014148.step1.purchase.json; step 2: test_data/TD-TC-014148.step2.timeout-reversal.json; step 3: test_data/TD-TC-014148.step3.timeout-reversal.json; step 4: test_data/TD-TC-014148.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014149 |  | PASS | step 1: test_data/TD-TC-014149.step1.purchase.json; step 2: test_data/TD-TC-014149.step2.reversal.json; step 3: test_data/TD-TC-014149.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014150 |  | PASS | step 1: test_data/TD-TC-014150.step1.purchase.json; step 2: test_data/TD-TC-014150.step2.timeout-reversal.json; step 3: test_data/TD-TC-014150.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014151 |  | PASS | step 1: test_data/TD-TC-014151.step1.purchase.json; step 2: test_data/TD-TC-014151.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014154 |  | PASS | test_data/TD-TC-014154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014156 |  | PASS | test_data/TD-TC-014156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014157 |  | PASS | test_data/TD-TC-014157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014158 |  | PASS | test_data/TD-TC-014158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014159 |  | PASS | test_data/TD-TC-014159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014300 |  | PASS | test_data/TD-TC-014300.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014301 |  | PASS | test_data/TD-TC-014301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014302 |  | PASS | test_data/TD-TC-014302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014303 |  | PASS | step 1: test_data/TD-TC-014303.step1.return.json; step 2: test_data/TD-TC-014303.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014304 |  | PASS | step 1: test_data/TD-TC-014304.step1.return.json; step 2: test_data/TD-TC-014304.step2.void-return.json; step 3: test_data/TD-TC-014304.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014305 |  | PASS | step 1: test_data/TD-TC-014305.step1.return.json; step 2: test_data/TD-TC-014305.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014306 |  | PASS | test_data/TD-TC-014306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014307 |  | PASS | test_data/TD-TC-014307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014308 |  | PASS | test_data/TD-TC-014308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014309 |  | PASS | test_data/TD-TC-014309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014310 |  | PASS | step 1: test_data/TD-TC-014310.step1.return.json; step 2: test_data/TD-TC-014310.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014311 |  | PASS | step 1: test_data/TD-TC-014311.step1.return.json; step 2: test_data/TD-TC-014311.step2.void-return.json; step 3: test_data/TD-TC-014311.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014312 |  | PASS | step 1: test_data/TD-TC-014312.step1.return.json; step 2: test_data/TD-TC-014312.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014313 |  | PASS | test_data/TD-TC-014313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014293 |  | PASS | test_data/TD-TC-014293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014294 |  | PASS | test_data/TD-TC-014294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014295 |  | PASS | test_data/TD-TC-014295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014296 |  | PASS | step 1: test_data/TD-TC-014296.step1.return.json; step 2: test_data/TD-TC-014296.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014297 |  | PASS | step 1: test_data/TD-TC-014297.step1.return.json; step 2: test_data/TD-TC-014297.step2.void-return.json; step 3: test_data/TD-TC-014297.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014298 |  | PASS | step 1: test_data/TD-TC-014298.step1.return.json; step 2: test_data/TD-TC-014298.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F0709637 | BUYPASS ATL105 Wells Fargo PayPoint Debit | TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F0709637 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Wells Fargo PayPoint Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014257** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014257.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014258** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014258.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014259** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014259.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014260** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014260.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014261** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014261.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014261.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014261.step2.cancellation.json`
  - **TC-014262** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014262.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014262.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014262.step2.completion.json`
  - **TC-014263** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014263.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014263.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014263.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014263.step3.reversal.json`
  - **TC-014264** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014264.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014264.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014264.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014264.step3.timeout-reversal.json`
  - **TC-014265** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014265.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014265.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014265.step2.completion.json`
  - **TC-014266** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014266.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014266.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014266.step2.completion.json`
  - **TC-014267** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014267.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014267.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014267.step2.cancellation.json`
  - **TC-014268** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014268.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014268.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014268.step2.split-tender.json`
  - **TC-014269** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014269.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014269.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014269.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014269.step3.cancellation.json`
  - **TC-014270** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014270.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014270.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014270.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014270.step3.totals.json`
  - **TC-014271** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014271.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014271.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014271.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014271.step3.totals.json`
  - **TC-014272** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014272.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014272.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014272.step2.totals.json`
  - **TC-014273** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014273.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014273.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014273.step2.completion.json`
  - **TC-014274** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-014274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014274.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014275** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014275.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014276** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014276.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014277** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014277.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014278** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014278.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014279** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014279.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014279.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014279.step2.cancellation.json`
  - **TC-014280** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014280.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014280.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014280.step2.completion.json`
  - **TC-014281** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014281.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014281.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014281.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014281.step3.reversal.json`
  - **TC-014282** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014282.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014282.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014282.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014282.step3.timeout-reversal.json`
  - **TC-014283** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014283.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014283.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014283.step2.completion.json`
  - **TC-014284** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014284.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014284.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014284.step2.completion.json`
  - **TC-014285** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014285.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014285.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014285.step2.cancellation.json`
  - **TC-014286** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014286.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014286.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014286.step2.split-tender.json`
  - **TC-014287** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014287.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014287.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014287.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014287.step3.cancellation.json`
  - **TC-014288** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014288.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014288.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014288.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014288.step3.totals.json`
  - **TC-014289** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014289.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014289.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014289.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014289.step3.totals.json`
  - **TC-014290** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014290.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014290.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014290.step2.totals.json`
  - **TC-014291** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014291.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014291.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014291.step2.completion.json`
  - **TC-014292** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014292.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014329** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014329.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014239** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014239.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014240** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014240.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014241** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014241.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014242** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014242.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014243** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014243.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014243.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014243.step2.cancellation.json`
  - **TC-014244** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014244.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014244.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014244.step2.completion.json`
  - **TC-014245** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014245.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014245.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014245.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014245.step3.reversal.json`
  - **TC-014246** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014246.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014246.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014246.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014246.step3.timeout-reversal.json`
  - **TC-014247** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014247.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014247.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014247.step2.completion.json`
  - **TC-014248** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014248.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014248.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014248.step2.completion.json`
  - **TC-014249** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014249.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014249.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014249.step2.cancellation.json`
  - **TC-014250** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014250.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014250.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014250.step2.split-tender.json`
  - **TC-014251** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014251.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014251.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014251.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014251.step3.cancellation.json`
  - **TC-014252** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014252.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014252.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014252.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014252.step3.totals.json`
  - **TC-014253** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014253.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014253.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014253.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014253.step3.totals.json`
  - **TC-014254** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014254.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014254.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014254.step2.totals.json`
  - **TC-014255** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014255.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014255.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014255.step2.completion.json`
  - **TC-014331** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014331.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-014332** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe — TC-014332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014332.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014319** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014319.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014320** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014320.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014321** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014321.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014322** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014322.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014322.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014322.step2.totals.json`
  - **TC-014323** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014323.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014324** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014324.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014325** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014325.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014326** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014326.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014327** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014327.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014327.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014327.step2.totals.json`
  - **TC-014328** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014328.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014314** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014314.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014315** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014315.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014316** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014316.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014317** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014317.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014317.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014317.step2.totals.json`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014160** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014160.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014161** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014161.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014162** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014164** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014164.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014165** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014165.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014166** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014166.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014167** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014167.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014168** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014168.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014170** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014170.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014171** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014171.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014178** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014178.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014179** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014179.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014180** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014180.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014181** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014181.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014182** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014182.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014182.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014182.step2.reversal.json`
  - **TC-014183** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014183.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014183.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014183.step2.timeout-reversal.json`
  - **TC-014184** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014184.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014184.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014184.step2.void.json`
  - **TC-014185** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014185.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014185.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014185.step2.timeout-reversal.json`
  - **TC-014186** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014186.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014186.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014186.step2.split-tender.json`
  - **TC-014187** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014187.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014187.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014187.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014187.step3.timeout-reversal.json`
  - **TC-014188** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014188.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014188.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014188.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014188.step3.purchase.json`
  - **TC-014189** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014189.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014189.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014189.step2.timeout-reversal.json`
  - **TC-014190** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014190.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014190.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014190.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014190.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014190.step4.timeout-reversal.json`
  - **TC-014191** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014191.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014191.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014191.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014191.step3.totals.json`
  - **TC-014192** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014192.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014192.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014192.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014192.step3.totals.json`
  - **TC-014193** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014193.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014193.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014193.step2.totals.json`
  - **TC-014195** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014195.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014196** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014196.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014198** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014198.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014199** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014199.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014200** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014200.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014201** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014201.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014203** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014203.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014204** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014204.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014205** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014205.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014206** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014206.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014207** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014207.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014209** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014209.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014210** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014210.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014217** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014217.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014218** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014218.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014219** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014219.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014220** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014220.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014221** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014221.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014222** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014222.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014222.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014222.step2.reversal.json`
  - **TC-014223** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014223.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014223.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014223.step2.timeout-reversal.json`
  - **TC-014224** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014224.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014224.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014224.step2.void.json`
  - **TC-014225** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014225.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014225.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014225.step2.timeout-reversal.json`
  - **TC-014226** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014226.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014226.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014226.step2.split-tender.json`
  - **TC-014227** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014227.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014227.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014227.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014227.step3.timeout-reversal.json`
  - **TC-014228** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014228.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014228.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014228.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014228.step3.purchase.json`
  - **TC-014229** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014229.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014229.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014229.step2.timeout-reversal.json`
  - **TC-014230** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014230.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014230.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014230.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014230.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014230.step4.timeout-reversal.json`
  - **TC-014231** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014231.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014231.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014231.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014231.step3.totals.json`
  - **TC-014232** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014232.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014232.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014232.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014232.step3.totals.json`
  - **TC-014233** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014233.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014233.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014233.step2.totals.json`
  - **TC-014235** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014235.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014236** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014236.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014238** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014238.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014115** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014115.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014116** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014116.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014117** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014117.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014119** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014119.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014120** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014120.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014121** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014121.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014122** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014122.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014123** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014123.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014125** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014125.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014126** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014126.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014133** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014133.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014134** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014134.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014135** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014135.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014136** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014136.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014137** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014137.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014138** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014138.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014139** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014139.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014140** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014140.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014140.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014140.step2.reversal.json`
  - **TC-014141** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014141.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014141.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014141.step2.timeout-reversal.json`
  - **TC-014142** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014142.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014142.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014142.step2.void.json`
  - **TC-014143** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014143.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014143.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014143.step2.timeout-reversal.json`
  - **TC-014144** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014144.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014144.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014144.step2.split-tender.json`
  - **TC-014145** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014145.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014145.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014145.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014145.step3.timeout-reversal.json`
  - **TC-014146** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014146.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014146.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014146.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014146.step3.purchase.json`
  - **TC-014147** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014147.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014147.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014147.step2.timeout-reversal.json`
  - **TC-014148** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014148.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014148.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014148.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014148.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014148.step4.timeout-reversal.json`
  - **TC-014149** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014149.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014149.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014149.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014149.step3.totals.json`
  - **TC-014150** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014150.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014150.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014150.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014150.step3.totals.json`
  - **TC-014151** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014151.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014151.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014151.step2.totals.json`
  - **TC-014154** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014154.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014156** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014156.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014157** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014157.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014158** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014158.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014159** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-014159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014159.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014300** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014300.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014301** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014301.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014302** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014302.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014303** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014303.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014303.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014303.step2.void-return.json`
  - **TC-014304** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014304.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014304.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014304.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014304.step3.totals.json`
  - **TC-014305** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014305.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014305.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014305.step2.totals.json`
  - **TC-014306** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014306.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014307** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014307.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014308** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014308.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014309** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014309.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014310** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014310.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014310.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014310.step2.void-return.json`
  - **TC-014311** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014311.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014311.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014311.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014311.step3.totals.json`
  - **TC-014312** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014312.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014312.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014312.step2.totals.json`
  - **TC-014313** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014313.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014293** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014293.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014294** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014294.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014295** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014295.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014296** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014296.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014296.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014296.step2.void-return.json`
  - **TC-014297** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014297.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014297.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014297.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014297.step3.totals.json`
  - **TC-014298** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014298.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014298.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014298.step2.totals.json`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
