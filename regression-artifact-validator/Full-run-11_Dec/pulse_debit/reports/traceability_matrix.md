# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-902e90cf78` · Filter `full-atl105` · Selection `{"network": ["PULSE"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:14:06.381248+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:14:09.262249+00:00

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
| Total scenarios / test cases | 174 / 377 |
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
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004302 |  | PASS | test_data/TD-TC-004302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004303 |  | PASS | test_data/TD-TC-004303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004304 |  | PASS | test_data/TD-TC-004304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004305 |  | PASS | test_data/TD-TC-004305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004306 |  | PASS | step 1: test_data/TD-TC-004306.step1.auth-only.json; step 2: test_data/TD-TC-004306.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004307 |  | PASS | step 1: test_data/TD-TC-004307.step1.auth-only.json; step 2: test_data/TD-TC-004307.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004308 |  | PASS | step 1: test_data/TD-TC-004308.step1.auth-only.json; step 2: test_data/TD-TC-004308.step2.completion.json; step 3: test_data/TD-TC-004308.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004309 |  | PASS | step 1: test_data/TD-TC-004309.step1.auth-only.json; step 2: test_data/TD-TC-004309.step2.completion.json; step 3: test_data/TD-TC-004309.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004310 |  | PASS | step 1: test_data/TD-TC-004310.step1.auth-only.json; step 2: test_data/TD-TC-004310.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004311 |  | PASS | step 1: test_data/TD-TC-004311.step1.auth-only.json; step 2: test_data/TD-TC-004311.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004312 |  | PASS | step 1: test_data/TD-TC-004312.step1.auth-only.json; step 2: test_data/TD-TC-004312.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004313 |  | PASS | step 1: test_data/TD-TC-004313.step1.auth-only.json; step 2: test_data/TD-TC-004313.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004314 |  | PASS | step 1: test_data/TD-TC-004314.step1.auth-only.json; step 2: test_data/TD-TC-004314.step2.cancellation.json; step 3: test_data/TD-TC-004314.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004315 |  | PASS | step 1: test_data/TD-TC-004315.step1.auth-only.json; step 2: test_data/TD-TC-004315.step2.cancellation.json; step 3: test_data/TD-TC-004315.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004316 |  | PASS | step 1: test_data/TD-TC-004316.step1.auth-only.json; step 2: test_data/TD-TC-004316.step2.completion.json; step 3: test_data/TD-TC-004316.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004317 |  | PASS | step 1: test_data/TD-TC-004317.step1.auth-only.json; step 2: test_data/TD-TC-004317.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004318 |  | PASS | step 1: test_data/TD-TC-004318.step1.auth-only.json; step 2: test_data/TD-TC-004318.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004319 |  | PASS | test_data/TD-TC-004319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004338 |  | PASS | test_data/TD-TC-004338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004339 |  | PASS | test_data/TD-TC-004339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004340 |  | PASS | test_data/TD-TC-004340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004341 |  | PASS | test_data/TD-TC-004341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004342 |  | PASS | step 1: test_data/TD-TC-004342.step1.auth-only.json; step 2: test_data/TD-TC-004342.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004343 |  | PASS | step 1: test_data/TD-TC-004343.step1.auth-only.json; step 2: test_data/TD-TC-004343.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004344 |  | PASS | step 1: test_data/TD-TC-004344.step1.auth-only.json; step 2: test_data/TD-TC-004344.step2.completion.json; step 3: test_data/TD-TC-004344.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004345 |  | PASS | step 1: test_data/TD-TC-004345.step1.auth-only.json; step 2: test_data/TD-TC-004345.step2.completion.json; step 3: test_data/TD-TC-004345.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004346 |  | PASS | step 1: test_data/TD-TC-004346.step1.auth-only.json; step 2: test_data/TD-TC-004346.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004347 |  | PASS | step 1: test_data/TD-TC-004347.step1.auth-only.json; step 2: test_data/TD-TC-004347.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004348 |  | PASS | step 1: test_data/TD-TC-004348.step1.auth-only.json; step 2: test_data/TD-TC-004348.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004349 |  | PASS | step 1: test_data/TD-TC-004349.step1.auth-only.json; step 2: test_data/TD-TC-004349.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004350 |  | PASS | step 1: test_data/TD-TC-004350.step1.auth-only.json; step 2: test_data/TD-TC-004350.step2.cancellation.json; step 3: test_data/TD-TC-004350.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004351 |  | PASS | step 1: test_data/TD-TC-004351.step1.auth-only.json; step 2: test_data/TD-TC-004351.step2.cancellation.json; step 3: test_data/TD-TC-004351.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004352 |  | PASS | step 1: test_data/TD-TC-004352.step1.auth-only.json; step 2: test_data/TD-TC-004352.step2.completion.json; step 3: test_data/TD-TC-004352.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004353 |  | PASS | step 1: test_data/TD-TC-004353.step1.auth-only.json; step 2: test_data/TD-TC-004353.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004354 |  | PASS | step 1: test_data/TD-TC-004354.step1.auth-only.json; step 2: test_data/TD-TC-004354.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-004355 |  | PASS | test_data/TD-TC-004355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004242 |  | PASS | test_data/TD-TC-004242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004243 |  | PASS | test_data/TD-TC-004243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004244 |  | PASS | test_data/TD-TC-004244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004245 |  | PASS | test_data/TD-TC-004245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004246 |  | PASS | step 1: test_data/TD-TC-004246.step1.auth-only.json; step 2: test_data/TD-TC-004246.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004247 |  | PASS | step 1: test_data/TD-TC-004247.step1.auth-only.json; step 2: test_data/TD-TC-004247.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004248 |  | PASS | step 1: test_data/TD-TC-004248.step1.auth-only.json; step 2: test_data/TD-TC-004248.step2.completion.json; step 3: test_data/TD-TC-004248.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004249 |  | PASS | step 1: test_data/TD-TC-004249.step1.auth-only.json; step 2: test_data/TD-TC-004249.step2.completion.json; step 3: test_data/TD-TC-004249.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004250 |  | PASS | step 1: test_data/TD-TC-004250.step1.auth-only.json; step 2: test_data/TD-TC-004250.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004251 |  | PASS | step 1: test_data/TD-TC-004251.step1.auth-only.json; step 2: test_data/TD-TC-004251.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004252 |  | PASS | step 1: test_data/TD-TC-004252.step1.auth-only.json; step 2: test_data/TD-TC-004252.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004253 |  | PASS | step 1: test_data/TD-TC-004253.step1.auth-only.json; step 2: test_data/TD-TC-004253.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004254 |  | PASS | step 1: test_data/TD-TC-004254.step1.auth-only.json; step 2: test_data/TD-TC-004254.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004255 |  | PASS | step 1: test_data/TD-TC-004255.step1.auth-only.json; step 2: test_data/TD-TC-004255.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004256 |  | PASS | step 1: test_data/TD-TC-004256.step1.auth-only.json; step 2: test_data/TD-TC-004256.step2.cancellation.json; step 3: test_data/TD-TC-004256.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004257 |  | PASS | step 1: test_data/TD-TC-004257.step1.auth-only.json; step 2: test_data/TD-TC-004257.step2.cancellation.json; step 3: test_data/TD-TC-004257.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004258 |  | PASS | step 1: test_data/TD-TC-004258.step1.auth-only.json; step 2: test_data/TD-TC-004258.step2.completion.json; step 3: test_data/TD-TC-004258.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004259 |  | PASS | step 1: test_data/TD-TC-004259.step1.auth-only.json; step 2: test_data/TD-TC-004259.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004260 |  | PASS | test_data/TD-TC-004260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004261 |  | PASS | step 1: test_data/TD-TC-004261.step1.auth-only.json; step 2: test_data/TD-TC-004261.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-004442 |  | PASS | test_data/TD-TC-004442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004263 |  | PASS | test_data/TD-TC-004263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004264 |  | PASS | test_data/TD-TC-004264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004265 |  | PASS | test_data/TD-TC-004265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004266 |  | PASS | test_data/TD-TC-004266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004267 |  | PASS | step 1: test_data/TD-TC-004267.step1.auth-only.json; step 2: test_data/TD-TC-004267.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004268 |  | PASS | step 1: test_data/TD-TC-004268.step1.auth-only.json; step 2: test_data/TD-TC-004268.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004269 |  | PASS | step 1: test_data/TD-TC-004269.step1.auth-only.json; step 2: test_data/TD-TC-004269.step2.completion.json; step 3: test_data/TD-TC-004269.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004270 |  | PASS | step 1: test_data/TD-TC-004270.step1.auth-only.json; step 2: test_data/TD-TC-004270.step2.completion.json; step 3: test_data/TD-TC-004270.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004271 |  | PASS | step 1: test_data/TD-TC-004271.step1.auth-only.json; step 2: test_data/TD-TC-004271.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004272 |  | PASS | step 1: test_data/TD-TC-004272.step1.auth-only.json; step 2: test_data/TD-TC-004272.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004273 |  | PASS | step 1: test_data/TD-TC-004273.step1.auth-only.json; step 2: test_data/TD-TC-004273.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004274 |  | PASS | step 1: test_data/TD-TC-004274.step1.auth-only.json; step 2: test_data/TD-TC-004274.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004275 |  | PASS | step 1: test_data/TD-TC-004275.step1.auth-only.json; step 2: test_data/TD-TC-004275.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004276 |  | PASS | step 1: test_data/TD-TC-004276.step1.auth-only.json; step 2: test_data/TD-TC-004276.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004277 |  | PASS | step 1: test_data/TD-TC-004277.step1.auth-only.json; step 2: test_data/TD-TC-004277.step2.cancellation.json; step 3: test_data/TD-TC-004277.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004278 |  | PASS | step 1: test_data/TD-TC-004278.step1.auth-only.json; step 2: test_data/TD-TC-004278.step2.cancellation.json; step 3: test_data/TD-TC-004278.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004279 |  | PASS | step 1: test_data/TD-TC-004279.step1.auth-only.json; step 2: test_data/TD-TC-004279.step2.completion.json; step 3: test_data/TD-TC-004279.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004280 |  | PASS | step 1: test_data/TD-TC-004280.step1.auth-only.json; step 2: test_data/TD-TC-004280.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004281 |  | PASS | test_data/TD-TC-004281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004282 |  | PASS | step 1: test_data/TD-TC-004282.step1.auth-only.json; step 2: test_data/TD-TC-004282.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004432 |  | PASS | test_data/TD-TC-004432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-004440 |  | PASS | test_data/TD-TC-004440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004320 |  | PASS | test_data/TD-TC-004320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004321 |  | PASS | test_data/TD-TC-004321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004322 |  | PASS | test_data/TD-TC-004322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004323 |  | PASS | test_data/TD-TC-004323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004324 |  | PASS | step 1: test_data/TD-TC-004324.step1.auth-only.json; step 2: test_data/TD-TC-004324.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004325 |  | PASS | step 1: test_data/TD-TC-004325.step1.auth-only.json; step 2: test_data/TD-TC-004325.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004326 |  | PASS | step 1: test_data/TD-TC-004326.step1.auth-only.json; step 2: test_data/TD-TC-004326.step2.completion.json; step 3: test_data/TD-TC-004326.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004327 |  | PASS | step 1: test_data/TD-TC-004327.step1.auth-only.json; step 2: test_data/TD-TC-004327.step2.completion.json; step 3: test_data/TD-TC-004327.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004328 |  | PASS | step 1: test_data/TD-TC-004328.step1.auth-only.json; step 2: test_data/TD-TC-004328.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004329 |  | PASS | step 1: test_data/TD-TC-004329.step1.auth-only.json; step 2: test_data/TD-TC-004329.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004330 |  | PASS | step 1: test_data/TD-TC-004330.step1.auth-only.json; step 2: test_data/TD-TC-004330.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004331 |  | PASS | step 1: test_data/TD-TC-004331.step1.auth-only.json; step 2: test_data/TD-TC-004331.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004332 |  | PASS | step 1: test_data/TD-TC-004332.step1.auth-only.json; step 2: test_data/TD-TC-004332.step2.cancellation.json; step 3: test_data/TD-TC-004332.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004333 |  | PASS | step 1: test_data/TD-TC-004333.step1.auth-only.json; step 2: test_data/TD-TC-004333.step2.cancellation.json; step 3: test_data/TD-TC-004333.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004334 |  | PASS | step 1: test_data/TD-TC-004334.step1.auth-only.json; step 2: test_data/TD-TC-004334.step2.completion.json; step 3: test_data/TD-TC-004334.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004335 |  | PASS | step 1: test_data/TD-TC-004335.step1.auth-only.json; step 2: test_data/TD-TC-004335.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004336 |  | PASS | step 1: test_data/TD-TC-004336.step1.auth-only.json; step 2: test_data/TD-TC-004336.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-004337 |  | PASS | test_data/TD-TC-004337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004284 |  | PASS | test_data/TD-TC-004284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004285 |  | PASS | test_data/TD-TC-004285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004286 |  | PASS | test_data/TD-TC-004286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004287 |  | PASS | test_data/TD-TC-004287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004288 |  | PASS | step 1: test_data/TD-TC-004288.step1.auth-only.json; step 2: test_data/TD-TC-004288.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004289 |  | PASS | step 1: test_data/TD-TC-004289.step1.auth-only.json; step 2: test_data/TD-TC-004289.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004290 |  | PASS | step 1: test_data/TD-TC-004290.step1.auth-only.json; step 2: test_data/TD-TC-004290.step2.completion.json; step 3: test_data/TD-TC-004290.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004291 |  | PASS | step 1: test_data/TD-TC-004291.step1.auth-only.json; step 2: test_data/TD-TC-004291.step2.completion.json; step 3: test_data/TD-TC-004291.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004292 |  | PASS | step 1: test_data/TD-TC-004292.step1.auth-only.json; step 2: test_data/TD-TC-004292.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004293 |  | PASS | step 1: test_data/TD-TC-004293.step1.auth-only.json; step 2: test_data/TD-TC-004293.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004294 |  | PASS | step 1: test_data/TD-TC-004294.step1.auth-only.json; step 2: test_data/TD-TC-004294.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004295 |  | PASS | step 1: test_data/TD-TC-004295.step1.auth-only.json; step 2: test_data/TD-TC-004295.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004296 |  | PASS | step 1: test_data/TD-TC-004296.step1.auth-only.json; step 2: test_data/TD-TC-004296.step2.cancellation.json; step 3: test_data/TD-TC-004296.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004297 |  | PASS | step 1: test_data/TD-TC-004297.step1.auth-only.json; step 2: test_data/TD-TC-004297.step2.cancellation.json; step 3: test_data/TD-TC-004297.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004298 |  | PASS | step 1: test_data/TD-TC-004298.step1.auth-only.json; step 2: test_data/TD-TC-004298.step2.completion.json; step 3: test_data/TD-TC-004298.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004299 |  | PASS | step 1: test_data/TD-TC-004299.step1.auth-only.json; step 2: test_data/TD-TC-004299.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-004300 |  | PASS | step 1: test_data/TD-TC-004300.step1.auth-only.json; step 2: test_data/TD-TC-004300.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004417 |  | PASS | test_data/TD-TC-004417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004418 |  | PASS | test_data/TD-TC-004418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004419 |  | PASS | test_data/TD-TC-004419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004420 |  | PASS | step 1: test_data/TD-TC-004420.step1.balance-inquiry.json; step 2: test_data/TD-TC-004420.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004421 |  | PASS | test_data/TD-TC-004421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-004427 |  | PASS | test_data/TD-TC-004427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-004428 |  | PASS | test_data/TD-TC-004428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-004429 |  | PASS | test_data/TD-TC-004429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-004430 |  | PASS | step 1: test_data/TD-TC-004430.step1.balance-inquiry.json; step 2: test_data/TD-TC-004430.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-004431 |  | PASS | test_data/TD-TC-004431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004400 |  | PASS | test_data/TD-TC-004400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004401 |  | PASS | test_data/TD-TC-004401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004402 |  | PASS | test_data/TD-TC-004402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004403 |  | PASS | step 1: test_data/TD-TC-004403.step1.balance-inquiry.json; step 2: test_data/TD-TC-004403.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004404 |  | PASS | test_data/TD-TC-004404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004435 |  | PASS | test_data/TD-TC-004435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-004438 |  | PASS | test_data/TD-TC-004438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-004406 |  | PASS | test_data/TD-TC-004406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-004407 |  | PASS | test_data/TD-TC-004407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-004408 |  | PASS | test_data/TD-TC-004408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-004409 |  | PASS | step 1: test_data/TD-TC-004409.step1.balance-inquiry.json; step 2: test_data/TD-TC-004409.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-004410 |  | PASS | test_data/TD-TC-004410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-004441 |  | PASS | test_data/TD-TC-004441.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-004422 |  | PASS | test_data/TD-TC-004422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-004423 |  | PASS | test_data/TD-TC-004423.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-004424 |  | PASS | test_data/TD-TC-004424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-004425 |  | PASS | step 1: test_data/TD-TC-004425.step1.balance-inquiry.json; step 2: test_data/TD-TC-004425.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-004426 |  | PASS | test_data/TD-TC-004426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-004412 |  | PASS | test_data/TD-TC-004412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-004413 |  | PASS | test_data/TD-TC-004413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-004414 |  | PASS | test_data/TD-TC-004414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-004415 |  | PASS | step 1: test_data/TD-TC-004415.step1.balance-inquiry.json; step 2: test_data/TD-TC-004415.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004121 |  | PASS | test_data/TD-TC-004121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004122 |  | PASS | test_data/TD-TC-004122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004123 |  | PASS | test_data/TD-TC-004123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004125 |  | PASS | test_data/TD-TC-004125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004126 |  | PASS | test_data/TD-TC-004126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004127 |  | PASS | test_data/TD-TC-004127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004128 |  | PASS | test_data/TD-TC-004128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004129 |  | PASS | test_data/TD-TC-004129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004131 |  | PASS | test_data/TD-TC-004131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004132 |  | PASS | test_data/TD-TC-004132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004139 |  | PASS | test_data/TD-TC-004139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004140 |  | PASS | test_data/TD-TC-004140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004141 |  | PASS | test_data/TD-TC-004141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004142 |  | PASS | test_data/TD-TC-004142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004143 |  | PASS | step 1: test_data/TD-TC-004143.step1.purchase.json; step 2: test_data/TD-TC-004143.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004144 |  | PASS | step 1: test_data/TD-TC-004144.step1.purchase.json; step 2: test_data/TD-TC-004144.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004145 |  | PASS | step 1: test_data/TD-TC-004145.step1.purchase.json; step 2: test_data/TD-TC-004145.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004146 |  | PASS | step 1: test_data/TD-TC-004146.step1.purchase.json; step 2: test_data/TD-TC-004146.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004147 |  | PASS | step 1: test_data/TD-TC-004147.step1.purchase.json; step 2: test_data/TD-TC-004147.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004148 |  | PASS | step 1: test_data/TD-TC-004148.step1.purchase.json; step 2: test_data/TD-TC-004148.step2.timeout-reversal.json; step 3: test_data/TD-TC-004148.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004149 |  | PASS | step 1: test_data/TD-TC-004149.step1.purchase.json; step 2: test_data/TD-TC-004149.step2.timeout-reversal.json; step 3: test_data/TD-TC-004149.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004150 |  | PASS | step 1: test_data/TD-TC-004150.step1.purchase.json; step 2: test_data/TD-TC-004150.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004151 |  | PASS | step 1: test_data/TD-TC-004151.step1.purchase.json; step 2: test_data/TD-TC-004151.step2.timeout-reversal.json; step 3: test_data/TD-TC-004151.step3.timeout-reversal.json; step 4: test_data/TD-TC-004151.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004152 |  | PASS | step 1: test_data/TD-TC-004152.step1.purchase.json; step 2: test_data/TD-TC-004152.step2.reversal.json; step 3: test_data/TD-TC-004152.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004153 |  | PASS | step 1: test_data/TD-TC-004153.step1.purchase.json; step 2: test_data/TD-TC-004153.step2.timeout-reversal.json; step 3: test_data/TD-TC-004153.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004154 |  | PASS | step 1: test_data/TD-TC-004154.step1.purchase.json; step 2: test_data/TD-TC-004154.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004156 |  | PASS | test_data/TD-TC-004156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004157 |  | PASS | test_data/TD-TC-004157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004159 |  | PASS | test_data/TD-TC-004159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004160 |  | PASS | test_data/TD-TC-004160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004201 |  | PASS | test_data/TD-TC-004201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004202 |  | PASS | test_data/TD-TC-004202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004203 |  | PASS | test_data/TD-TC-004203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004205 |  | PASS | test_data/TD-TC-004205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004206 |  | PASS | test_data/TD-TC-004206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004207 |  | PASS | test_data/TD-TC-004207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004208 |  | PASS | test_data/TD-TC-004208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004209 |  | PASS | test_data/TD-TC-004209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004211 |  | PASS | test_data/TD-TC-004211.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004212 |  | PASS | test_data/TD-TC-004212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004219 |  | PASS | test_data/TD-TC-004219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004220 |  | PASS | test_data/TD-TC-004220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004221 |  | PASS | test_data/TD-TC-004221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004222 |  | PASS | test_data/TD-TC-004222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004223 |  | PASS | test_data/TD-TC-004223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004224 |  | PASS | step 1: test_data/TD-TC-004224.step1.purchase.json; step 2: test_data/TD-TC-004224.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004225 |  | PASS | step 1: test_data/TD-TC-004225.step1.purchase.json; step 2: test_data/TD-TC-004225.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004226 |  | PASS | step 1: test_data/TD-TC-004226.step1.purchase.json; step 2: test_data/TD-TC-004226.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004227 |  | PASS | step 1: test_data/TD-TC-004227.step1.purchase.json; step 2: test_data/TD-TC-004227.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004228 |  | PASS | step 1: test_data/TD-TC-004228.step1.purchase.json; step 2: test_data/TD-TC-004228.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004229 |  | PASS | step 1: test_data/TD-TC-004229.step1.purchase.json; step 2: test_data/TD-TC-004229.step2.timeout-reversal.json; step 3: test_data/TD-TC-004229.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004230 |  | PASS | step 1: test_data/TD-TC-004230.step1.purchase.json; step 2: test_data/TD-TC-004230.step2.timeout-reversal.json; step 3: test_data/TD-TC-004230.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004231 |  | PASS | step 1: test_data/TD-TC-004231.step1.purchase.json; step 2: test_data/TD-TC-004231.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004232 |  | PASS | step 1: test_data/TD-TC-004232.step1.purchase.json; step 2: test_data/TD-TC-004232.step2.timeout-reversal.json; step 3: test_data/TD-TC-004232.step3.timeout-reversal.json; step 4: test_data/TD-TC-004232.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004233 |  | PASS | step 1: test_data/TD-TC-004233.step1.purchase.json; step 2: test_data/TD-TC-004233.step2.reversal.json; step 3: test_data/TD-TC-004233.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004234 |  | PASS | step 1: test_data/TD-TC-004234.step1.purchase.json; step 2: test_data/TD-TC-004234.step2.timeout-reversal.json; step 3: test_data/TD-TC-004234.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004235 |  | PASS | step 1: test_data/TD-TC-004235.step1.purchase.json; step 2: test_data/TD-TC-004235.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004237 |  | PASS | test_data/TD-TC-004237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004238 |  | PASS | test_data/TD-TC-004238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004240 |  | PASS | test_data/TD-TC-004240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-004241 |  | PASS | test_data/TD-TC-004241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003981 |  | PASS | test_data/TD-TC-003981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003982 |  | PASS | test_data/TD-TC-003982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003983 |  | PASS | test_data/TD-TC-003983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003985 |  | PASS | test_data/TD-TC-003985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003986 |  | PASS | test_data/TD-TC-003986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003987 |  | PASS | test_data/TD-TC-003987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003988 |  | PASS | test_data/TD-TC-003988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003989 |  | PASS | test_data/TD-TC-003989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003991 |  | PASS | test_data/TD-TC-003991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003992 |  | PASS | test_data/TD-TC-003992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003999 |  | PASS | test_data/TD-TC-003999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004000 |  | PASS | test_data/TD-TC-004000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004001 |  | PASS | test_data/TD-TC-004001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004002 |  | PASS | test_data/TD-TC-004002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004003 |  | PASS | test_data/TD-TC-004003.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004005 |  | PASS | test_data/TD-TC-004005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004006 |  | PASS | test_data/TD-TC-004006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004007 |  | PASS | test_data/TD-TC-004007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004008 |  | PASS | step 1: test_data/TD-TC-004008.step1.purchase.json; step 2: test_data/TD-TC-004008.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004009 |  | PASS | step 1: test_data/TD-TC-004009.step1.purchase.json; step 2: test_data/TD-TC-004009.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004010 |  | PASS | step 1: test_data/TD-TC-004010.step1.purchase.json; step 2: test_data/TD-TC-004010.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004011 |  | PASS | step 1: test_data/TD-TC-004011.step1.purchase.json; step 2: test_data/TD-TC-004011.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004012 |  | PASS | step 1: test_data/TD-TC-004012.step1.purchase.json; step 2: test_data/TD-TC-004012.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004013 |  | PASS | step 1: test_data/TD-TC-004013.step1.purchase.json; step 2: test_data/TD-TC-004013.step2.timeout-reversal.json; step 3: test_data/TD-TC-004013.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004014 |  | PASS | step 1: test_data/TD-TC-004014.step1.purchase.json; step 2: test_data/TD-TC-004014.step2.timeout-reversal.json; step 3: test_data/TD-TC-004014.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004015 |  | PASS | step 1: test_data/TD-TC-004015.step1.purchase.json; step 2: test_data/TD-TC-004015.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004016 |  | PASS | step 1: test_data/TD-TC-004016.step1.purchase.json; step 2: test_data/TD-TC-004016.step2.timeout-reversal.json; step 3: test_data/TD-TC-004016.step3.timeout-reversal.json; step 4: test_data/TD-TC-004016.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004017 |  | PASS | step 1: test_data/TD-TC-004017.step1.purchase.json; step 2: test_data/TD-TC-004017.step2.reversal.json; step 3: test_data/TD-TC-004017.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004018 |  | PASS | step 1: test_data/TD-TC-004018.step1.purchase.json; step 2: test_data/TD-TC-004018.step2.timeout-reversal.json; step 3: test_data/TD-TC-004018.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004019 |  | PASS | step 1: test_data/TD-TC-004019.step1.purchase.json; step 2: test_data/TD-TC-004019.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004022 |  | PASS | test_data/TD-TC-004022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004024 |  | PASS | test_data/TD-TC-004024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004025 |  | PASS | test_data/TD-TC-004025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004026 |  | PASS | test_data/TD-TC-004026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004037 |  | PASS | test_data/TD-TC-004037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004038 |  | PASS | test_data/TD-TC-004038.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004039 |  | PASS | test_data/TD-TC-004039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004439 |  | PASS | test_data/TD-TC-004439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004040 |  | PASS | test_data/TD-TC-004040.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004041 |  | PASS | test_data/TD-TC-004041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004042 |  | PASS | test_data/TD-TC-004042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004044 |  | PASS | test_data/TD-TC-004044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004045 |  | PASS | test_data/TD-TC-004045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004046 |  | PASS | test_data/TD-TC-004046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004047 |  | PASS | test_data/TD-TC-004047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004048 |  | PASS | test_data/TD-TC-004048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004050 |  | PASS | test_data/TD-TC-004050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004051 |  | PASS | test_data/TD-TC-004051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004058 |  | PASS | test_data/TD-TC-004058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004059 |  | PASS | test_data/TD-TC-004059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004060 |  | PASS | test_data/TD-TC-004060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004062 |  | PASS | test_data/TD-TC-004062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004063 |  | PASS | step 1: test_data/TD-TC-004063.step1.purchase.json; step 2: test_data/TD-TC-004063.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004064 |  | PASS | step 1: test_data/TD-TC-004064.step1.purchase.json; step 2: test_data/TD-TC-004064.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004065 |  | PASS | step 1: test_data/TD-TC-004065.step1.purchase.json; step 2: test_data/TD-TC-004065.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004066 |  | PASS | step 1: test_data/TD-TC-004066.step1.purchase.json; step 2: test_data/TD-TC-004066.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004067 |  | PASS | step 1: test_data/TD-TC-004067.step1.purchase.json; step 2: test_data/TD-TC-004067.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004068 |  | PASS | step 1: test_data/TD-TC-004068.step1.purchase.json; step 2: test_data/TD-TC-004068.step2.timeout-reversal.json; step 3: test_data/TD-TC-004068.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004069 |  | PASS | step 1: test_data/TD-TC-004069.step1.purchase.json; step 2: test_data/TD-TC-004069.step2.timeout-reversal.json; step 3: test_data/TD-TC-004069.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004070 |  | PASS | step 1: test_data/TD-TC-004070.step1.purchase.json; step 2: test_data/TD-TC-004070.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004071 |  | PASS | step 1: test_data/TD-TC-004071.step1.purchase.json; step 2: test_data/TD-TC-004071.step2.timeout-reversal.json; step 3: test_data/TD-TC-004071.step3.timeout-reversal.json; step 4: test_data/TD-TC-004071.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004072 |  | PASS | step 1: test_data/TD-TC-004072.step1.purchase.json; step 2: test_data/TD-TC-004072.step2.reversal.json; step 3: test_data/TD-TC-004072.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004073 |  | PASS | step 1: test_data/TD-TC-004073.step1.purchase.json; step 2: test_data/TD-TC-004073.step2.timeout-reversal.json; step 3: test_data/TD-TC-004073.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004074 |  | PASS | step 1: test_data/TD-TC-004074.step1.purchase.json; step 2: test_data/TD-TC-004074.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004077 |  | PASS | test_data/TD-TC-004077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004079 |  | PASS | test_data/TD-TC-004079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004080 |  | PASS | test_data/TD-TC-004080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004161 |  | PASS | test_data/TD-TC-004161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004162 |  | PASS | test_data/TD-TC-004162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004163 |  | PASS | test_data/TD-TC-004163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004165 |  | PASS | test_data/TD-TC-004165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004166 |  | PASS | test_data/TD-TC-004166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004167 |  | PASS | test_data/TD-TC-004167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004168 |  | PASS | test_data/TD-TC-004168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004169 |  | PASS | test_data/TD-TC-004169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004171 |  | PASS | test_data/TD-TC-004171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004172 |  | PASS | test_data/TD-TC-004172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004179 |  | PASS | test_data/TD-TC-004179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004180 |  | PASS | test_data/TD-TC-004180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004181 |  | PASS | test_data/TD-TC-004181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004182 |  | PASS | test_data/TD-TC-004182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004183 |  | PASS | step 1: test_data/TD-TC-004183.step1.purchase.json; step 2: test_data/TD-TC-004183.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004184 |  | PASS | step 1: test_data/TD-TC-004184.step1.purchase.json; step 2: test_data/TD-TC-004184.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004185 |  | PASS | step 1: test_data/TD-TC-004185.step1.purchase.json; step 2: test_data/TD-TC-004185.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004186 |  | PASS | step 1: test_data/TD-TC-004186.step1.purchase.json; step 2: test_data/TD-TC-004186.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004187 |  | PASS | step 1: test_data/TD-TC-004187.step1.purchase.json; step 2: test_data/TD-TC-004187.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004188 |  | PASS | step 1: test_data/TD-TC-004188.step1.purchase.json; step 2: test_data/TD-TC-004188.step2.timeout-reversal.json; step 3: test_data/TD-TC-004188.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004189 |  | PASS | step 1: test_data/TD-TC-004189.step1.purchase.json; step 2: test_data/TD-TC-004189.step2.timeout-reversal.json; step 3: test_data/TD-TC-004189.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004190 |  | PASS | step 1: test_data/TD-TC-004190.step1.purchase.json; step 2: test_data/TD-TC-004190.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004191 |  | PASS | step 1: test_data/TD-TC-004191.step1.purchase.json; step 2: test_data/TD-TC-004191.step2.timeout-reversal.json; step 3: test_data/TD-TC-004191.step3.timeout-reversal.json; step 4: test_data/TD-TC-004191.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004192 |  | PASS | step 1: test_data/TD-TC-004192.step1.purchase.json; step 2: test_data/TD-TC-004192.step2.reversal.json; step 3: test_data/TD-TC-004192.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004193 |  | PASS | step 1: test_data/TD-TC-004193.step1.purchase.json; step 2: test_data/TD-TC-004193.step2.timeout-reversal.json; step 3: test_data/TD-TC-004193.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004194 |  | PASS | step 1: test_data/TD-TC-004194.step1.purchase.json; step 2: test_data/TD-TC-004194.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004196 |  | PASS | test_data/TD-TC-004196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004197 |  | PASS | test_data/TD-TC-004197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004199 |  | PASS | test_data/TD-TC-004199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004200 |  | PASS | test_data/TD-TC-004200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004081 |  | PASS | test_data/TD-TC-004081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004082 |  | PASS | test_data/TD-TC-004082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004083 |  | PASS | test_data/TD-TC-004083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004085 |  | PASS | test_data/TD-TC-004085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004086 |  | PASS | test_data/TD-TC-004086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004087 |  | PASS | test_data/TD-TC-004087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004088 |  | PASS | test_data/TD-TC-004088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004089 |  | PASS | test_data/TD-TC-004089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004091 |  | PASS | test_data/TD-TC-004091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004092 |  | PASS | test_data/TD-TC-004092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004099 |  | PASS | test_data/TD-TC-004099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004100 |  | PASS | test_data/TD-TC-004100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004101 |  | PASS | test_data/TD-TC-004101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004102 |  | PASS | test_data/TD-TC-004102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004103 |  | PASS | step 1: test_data/TD-TC-004103.step1.purchase.json; step 2: test_data/TD-TC-004103.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004104 |  | PASS | step 1: test_data/TD-TC-004104.step1.purchase.json; step 2: test_data/TD-TC-004104.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004105 |  | PASS | step 1: test_data/TD-TC-004105.step1.purchase.json; step 2: test_data/TD-TC-004105.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004106 |  | PASS | step 1: test_data/TD-TC-004106.step1.purchase.json; step 2: test_data/TD-TC-004106.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004107 |  | PASS | step 1: test_data/TD-TC-004107.step1.purchase.json; step 2: test_data/TD-TC-004107.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004108 |  | PASS | step 1: test_data/TD-TC-004108.step1.purchase.json; step 2: test_data/TD-TC-004108.step2.timeout-reversal.json; step 3: test_data/TD-TC-004108.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004109 |  | PASS | step 1: test_data/TD-TC-004109.step1.purchase.json; step 2: test_data/TD-TC-004109.step2.timeout-reversal.json; step 3: test_data/TD-TC-004109.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004110 |  | PASS | step 1: test_data/TD-TC-004110.step1.purchase.json; step 2: test_data/TD-TC-004110.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004111 |  | PASS | step 1: test_data/TD-TC-004111.step1.purchase.json; step 2: test_data/TD-TC-004111.step2.timeout-reversal.json; step 3: test_data/TD-TC-004111.step3.timeout-reversal.json; step 4: test_data/TD-TC-004111.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004112 |  | PASS | step 1: test_data/TD-TC-004112.step1.purchase.json; step 2: test_data/TD-TC-004112.step2.reversal.json; step 3: test_data/TD-TC-004112.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004113 |  | PASS | step 1: test_data/TD-TC-004113.step1.purchase.json; step 2: test_data/TD-TC-004113.step2.timeout-reversal.json; step 3: test_data/TD-TC-004113.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004114 |  | PASS | step 1: test_data/TD-TC-004114.step1.purchase.json; step 2: test_data/TD-TC-004114.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004117 |  | PASS | test_data/TD-TC-004117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004119 |  | PASS | test_data/TD-TC-004119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004120 |  | PASS | test_data/TD-TC-004120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004433 |  | PASS | test_data/TD-TC-004433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004379 |  | PASS | test_data/TD-TC-004379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004380 |  | PASS | test_data/TD-TC-004380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004381 |  | PASS | test_data/TD-TC-004381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004382 |  | PASS | step 1: test_data/TD-TC-004382.step1.return.json; step 2: test_data/TD-TC-004382.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004383 |  | PASS | step 1: test_data/TD-TC-004383.step1.return.json; step 2: test_data/TD-TC-004383.step2.void-return.json; step 3: test_data/TD-TC-004383.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004384 |  | PASS | step 1: test_data/TD-TC-004384.step1.return.json; step 2: test_data/TD-TC-004384.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004385 |  | PASS | test_data/TD-TC-004385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004393 |  | PASS | test_data/TD-TC-004393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004394 |  | PASS | test_data/TD-TC-004394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004395 |  | PASS | test_data/TD-TC-004395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004396 |  | PASS | step 1: test_data/TD-TC-004396.step1.return.json; step 2: test_data/TD-TC-004396.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004397 |  | PASS | step 1: test_data/TD-TC-004397.step1.return.json; step 2: test_data/TD-TC-004397.step2.void-return.json; step 3: test_data/TD-TC-004397.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004398 |  | PASS | step 1: test_data/TD-TC-004398.step1.return.json; step 2: test_data/TD-TC-004398.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-004399 |  | PASS | test_data/TD-TC-004399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004356 |  | PASS | test_data/TD-TC-004356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004357 |  | PASS | test_data/TD-TC-004357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004358 |  | PASS | test_data/TD-TC-004358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004359 |  | PASS | step 1: test_data/TD-TC-004359.step1.return.json; step 2: test_data/TD-TC-004359.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004360 |  | PASS | step 1: test_data/TD-TC-004360.step1.return.json; step 2: test_data/TD-TC-004360.step2.void-return.json; step 3: test_data/TD-TC-004360.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004361 |  | PASS | step 1: test_data/TD-TC-004361.step1.return.json; step 2: test_data/TD-TC-004361.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004362 |  | PASS | test_data/TD-TC-004362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004436 |  | PASS | test_data/TD-TC-004436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004364 |  | PASS | test_data/TD-TC-004364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004365 |  | PASS | test_data/TD-TC-004365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004366 |  | PASS | test_data/TD-TC-004366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004367 |  | PASS | step 1: test_data/TD-TC-004367.step1.return.json; step 2: test_data/TD-TC-004367.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004368 |  | PASS | step 1: test_data/TD-TC-004368.step1.return.json; step 2: test_data/TD-TC-004368.step2.void-return.json; step 3: test_data/TD-TC-004368.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004369 |  | PASS | step 1: test_data/TD-TC-004369.step1.return.json; step 2: test_data/TD-TC-004369.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004370 |  | PASS | test_data/TD-TC-004370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004437 |  | PASS | test_data/TD-TC-004437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004386 |  | PASS | test_data/TD-TC-004386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004387 |  | PASS | test_data/TD-TC-004387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004388 |  | PASS | test_data/TD-TC-004388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004389 |  | PASS | step 1: test_data/TD-TC-004389.step1.return.json; step 2: test_data/TD-TC-004389.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004390 |  | PASS | step 1: test_data/TD-TC-004390.step1.return.json; step 2: test_data/TD-TC-004390.step2.void-return.json; step 3: test_data/TD-TC-004390.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004391 |  | PASS | step 1: test_data/TD-TC-004391.step1.return.json; step 2: test_data/TD-TC-004391.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004392 |  | PASS | test_data/TD-TC-004392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004372 |  | PASS | test_data/TD-TC-004372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004373 |  | PASS | test_data/TD-TC-004373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004374 |  | PASS | test_data/TD-TC-004374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004375 |  | PASS | step 1: test_data/TD-TC-004375.step1.return.json; step 2: test_data/TD-TC-004375.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004376 |  | PASS | step 1: test_data/TD-TC-004376.step1.return.json; step 2: test_data/TD-TC-004376.step2.void-return.json; step 3: test_data/TD-TC-004376.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004377 |  | PASS | step 1: test_data/TD-TC-004377.step1.return.json; step 2: test_data/TD-TC-004377.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-11F3E8BD | BUYPASS ATL105 PULSE Debit | TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-11F3E8BD — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 PULSE Debit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004302** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004302.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004303** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004303.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004304** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004304.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004305** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004305.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004306** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004306.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004306.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004306.step2.cancellation.json`
  - **TC-004307** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004307.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004307.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004307.step2.completion.json`
  - **TC-004308** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004308.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004308.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004308.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004308.step3.reversal.json`
  - **TC-004309** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004309.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004309.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004309.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004309.step3.timeout-reversal.json`
  - **TC-004310** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004310.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004310.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004310.step2.completion.json`
  - **TC-004311** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004311.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004311.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004311.step2.completion.json`
  - **TC-004312** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004312.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004312.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004312.step2.cancellation.json`
  - **TC-004313** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004313.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004313.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004313.step2.split-tender.json`
  - **TC-004314** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004314.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004314.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004314.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004314.step3.cancellation.json`
  - **TC-004315** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004315.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004315.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004315.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004315.step3.totals.json`
  - **TC-004316** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004316.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004316.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004316.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004316.step3.totals.json`
  - **TC-004317** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004317.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004317.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004317.step2.totals.json`
  - **TC-004318** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004318.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004318.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004318.step2.completion.json`
  - **TC-004319** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe — TC-004319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004319.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004338** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004338.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004339** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004339.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004340** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004340.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004341** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004341.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004342** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004342.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004342.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004342.step2.cancellation.json`
  - **TC-004343** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004343.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004343.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004343.step2.completion.json`
  - **TC-004344** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004344.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004344.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004344.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004344.step3.reversal.json`
  - **TC-004345** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004345.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004345.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004345.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004345.step3.timeout-reversal.json`
  - **TC-004346** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004346.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004346.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004346.step2.completion.json`
  - **TC-004347** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004347.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004347.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004347.step2.completion.json`
  - **TC-004348** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004348.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004348.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004348.step2.cancellation.json`
  - **TC-004349** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004349.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004349.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004349.step2.split-tender.json`
  - **TC-004350** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004350.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004350.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004350.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004350.step3.cancellation.json`
  - **TC-004351** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004351.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004351.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004351.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004351.step3.totals.json`
  - **TC-004352** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004352.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004352.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004352.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004352.step3.totals.json`
  - **TC-004353** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004353.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004353.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004353.step2.totals.json`
  - **TC-004354** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004354.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004354.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004354.step2.completion.json`
  - **TC-004355** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device — TC-004355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004355.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004242** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004242.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004243** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004243.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004244** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004244.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004245** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004245.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004246** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004246.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004246.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004246.step2.cancellation.json`
  - **TC-004247** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004247.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004247.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004247.step2.completion.json`
  - **TC-004248** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004248.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004248.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004248.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004248.step3.reversal.json`
  - **TC-004249** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004249.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004249.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004249.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004249.step3.timeout-reversal.json`
  - **TC-004250** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004250.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004250.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004250.step2.completion.json`
  - **TC-004251** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004251.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004251.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004251.step2.completion.json`
  - **TC-004252** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004252.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004252.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004252.step2.cancellation.json`
  - **TC-004253** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004253.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004253.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004253.step2.split-tender.json`
  - **TC-004254** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004254.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004254.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004254.step2.completion.json`
  - **TC-004255** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004255.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004255.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004255.step2.completion.json`
  - **TC-004256** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004256.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004256.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004256.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004256.step3.cancellation.json`
  - **TC-004257** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004257.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004257.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004257.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004257.step3.totals.json`
  - **TC-004258** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004258.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004258.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004258.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004258.step3.totals.json`
  - **TC-004259** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004259.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004259.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004259.step2.totals.json`
  - **TC-004260** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004260.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004261** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004261.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004261.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004261.step2.completion.json`
  - **TC-004442** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip — TC-004442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004442.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004263** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004263.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004264** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004264.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004265** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004265.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004266** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004266.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004267** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004267.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004267.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004267.step2.cancellation.json`
  - **TC-004268** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004268.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004268.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004268.step2.completion.json`
  - **TC-004269** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004269.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004269.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004269.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004269.step3.reversal.json`
  - **TC-004270** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004270.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004270.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004270.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004270.step3.timeout-reversal.json`
  - **TC-004271** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004271.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004271.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004271.step2.completion.json`
  - **TC-004272** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004272.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004272.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004272.step2.completion.json`
  - **TC-004273** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004273.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004273.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004273.step2.cancellation.json`
  - **TC-004274** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004274.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004274.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004274.step2.split-tender.json`
  - **TC-004275** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004275.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004275.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004275.step2.completion.json`
  - **TC-004276** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004276.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004276.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004276.step2.completion.json`
  - **TC-004277** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004277.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004277.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004277.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004277.step3.cancellation.json`
  - **TC-004278** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004278.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004278.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004278.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004278.step3.totals.json`
  - **TC-004279** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004279.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004279.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004279.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004279.step3.totals.json`
  - **TC-004280** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004280.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004280.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004280.step2.totals.json`
  - **TC-004281** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004281.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004282** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004282.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004282.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004282.step2.completion.json`
  - **TC-004432** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004432.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-004440** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip — TC-004440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004440.json` — 4 segments, 34 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004320** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004320.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004321** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004321.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004322** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004322.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004323** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004323.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004324** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004324.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004324.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004324.step2.cancellation.json`
  - **TC-004325** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004325.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004325.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004325.step2.completion.json`
  - **TC-004326** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004326.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004326.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004326.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004326.step3.reversal.json`
  - **TC-004327** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004327.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004327.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004327.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004327.step3.timeout-reversal.json`
  - **TC-004328** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004328.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004328.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004328.step2.completion.json`
  - **TC-004329** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004329.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004329.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004329.step2.completion.json`
  - **TC-004330** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004330.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004330.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004330.step2.cancellation.json`
  - **TC-004331** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004331.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004331.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004331.step2.split-tender.json`
  - **TC-004332** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004332.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004332.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004332.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004332.step3.cancellation.json`
  - **TC-004333** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004333.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004333.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004333.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004333.step3.totals.json`
  - **TC-004334** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004334.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004334.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004334.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004334.step3.totals.json`
  - **TC-004335** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004335.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004335.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004335.step2.totals.json`
  - **TC-004336** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004336.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004336.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004336.step2.completion.json`
  - **TC-004337** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback — TC-004337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004337.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004284** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004284.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004285** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004285.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004286** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004286.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004287** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004287.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004288** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004288.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004288.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004288.step2.cancellation.json`
  - **TC-004289** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004289.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004289.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004289.step2.completion.json`
  - **TC-004290** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004290.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004290.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004290.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-004290.step3.reversal.json`
  - **TC-004291** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004291.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004291.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004291.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004291.step3.timeout-reversal.json`
  - **TC-004292** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004292.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004292.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004292.step2.completion.json`
  - **TC-004293** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004293.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004293.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004293.step2.completion.json`
  - **TC-004294** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004294.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004294.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004294.step2.cancellation.json`
  - **TC-004295** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004295.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004295.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-004295.step2.split-tender.json`
  - **TC-004296** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004296.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004296.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004296.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-004296.step3.cancellation.json`
  - **TC-004297** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004297.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004297.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-004297.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004297.step3.totals.json`
  - **TC-004298** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004298.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004298.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004298.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004298.step3.totals.json`
  - **TC-004299** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004299.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004299.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004299.step2.totals.json`
  - **TC-004300** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe — TC-004300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004300.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-004300.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-004300.step2.completion.json`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004417** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-004417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004417.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004418** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-004418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004418.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004419** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-004419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004419.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004420** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-004420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004420.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-004420.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004420.step2.totals.json`
  - **TC-004421** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-004421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004421.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004427** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-004427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004427.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004428** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-004428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004428.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004429** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-004429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004429.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004430** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-004430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004430.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-004430.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004430.step2.totals.json`
  - **TC-004431** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-004431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004431.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004400** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004400.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004401** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004401.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004402** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004402.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004403** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004403.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-004403.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004403.step2.totals.json`
  - **TC-004404** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004404.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004435** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004435.json` — 4 segments, 31 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004438** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip — TC-004438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004438.json` — 4 segments, 32 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004406** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip — TC-004406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004406.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004407** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip — TC-004407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004407.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004408** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip — TC-004408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004408.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004409** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip — TC-004409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004409.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-004409.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004409.step2.totals.json`
  - **TC-004410** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip — TC-004410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004410.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004441** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip — TC-004441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004441.json` — 4 segments, 33 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004422** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback — TC-004422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004422.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004423** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback — TC-004423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004423.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004424** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback — TC-004424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004424.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004425** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback — TC-004425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004425.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-004425.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004425.step2.totals.json`
  - **TC-004426** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback — TC-004426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004426.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004412** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe — TC-004412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004412.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004413** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe — TC-004413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004413.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004414** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe — TC-004414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004414.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-004415** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe — TC-004415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004415.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-004415.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004415.step2.totals.json`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004121** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004121.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004122** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004122.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004123** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004123.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004125** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004125.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004126** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004126.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004127** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004127.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004128** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004128.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004129** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004129.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004131** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004131.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004132** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004132.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004139** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004139.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004140** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004140.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004141** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004141.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004142** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004142.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004143** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004143.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004143.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004143.step2.reversal.json`
  - **TC-004144** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004144.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004144.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004144.step2.timeout-reversal.json`
  - **TC-004145** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004145.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004145.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004145.step2.void.json`
  - **TC-004146** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004146.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004146.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004146.step2.timeout-reversal.json`
  - **TC-004147** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004147.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004147.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004147.step2.split-tender.json`
  - **TC-004148** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004148.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004148.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004148.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004148.step3.timeout-reversal.json`
  - **TC-004149** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004149.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004149.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004149.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004149.step3.purchase.json`
  - **TC-004150** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004150.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004150.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004150.step2.timeout-reversal.json`
  - **TC-004151** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004151.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004151.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004151.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004151.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004151.step4.timeout-reversal.json`
  - **TC-004152** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004152.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004152.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004152.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004152.step3.totals.json`
  - **TC-004153** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004153.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004153.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004153.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004153.step3.totals.json`
  - **TC-004154** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004154.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004154.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004154.step2.totals.json`
  - **TC-004156** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004156.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004157** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004157.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004159** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004159.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004160** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004160.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004201** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004201.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004202** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004202.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004203** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004203.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004205** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004205.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004206** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004206.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004207** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004207.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004208** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004208.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004209** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004209.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004211.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004212** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004212.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004219** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004219.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004220** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004220.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004221** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004221.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004222** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004222.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004223** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004223.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004224** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004224.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004224.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004224.step2.reversal.json`
  - **TC-004225** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004225.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004225.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004225.step2.timeout-reversal.json`
  - **TC-004226** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004226.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004226.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004226.step2.void.json`
  - **TC-004227** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004227.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004227.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004227.step2.timeout-reversal.json`
  - **TC-004228** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004228.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004228.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004228.step2.split-tender.json`
  - **TC-004229** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004229.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004229.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004229.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004229.step3.timeout-reversal.json`
  - **TC-004230** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004230.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004230.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004230.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004230.step3.purchase.json`
  - **TC-004231** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004231.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004231.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004231.step2.timeout-reversal.json`
  - **TC-004232** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004232.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004232.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004232.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004232.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004232.step4.timeout-reversal.json`
  - **TC-004233** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004233.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004233.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004233.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004233.step3.totals.json`
  - **TC-004234** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004234.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004234.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004234.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004234.step3.totals.json`
  - **TC-004235** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004235.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004235.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004235.step2.totals.json`
  - **TC-004237** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004237.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004238** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004238.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004240** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004240.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004241** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-004241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004241.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003981** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003981.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003982** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003982.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003983** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003983.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003985** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003985.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003986** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003986.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003987** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003987.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003988** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003988.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003989** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003989.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003991** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003991.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003992** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003992.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003999** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-003999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003999.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004000** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004000.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004001** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004001.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004002** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004002.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004003** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004003.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004005** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004005.json` — 4 segments, 42 elements (17 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004006** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004006.json` — 4 segments, 39 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004007** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004007.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004008** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004008.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004008.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004008.step2.reversal.json`
  - **TC-004009** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004009.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004009.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004009.step2.timeout-reversal.json`
  - **TC-004010** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004010.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004010.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004010.step2.void.json`
  - **TC-004011** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004011.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004011.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004011.step2.timeout-reversal.json`
  - **TC-004012** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004012.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004012.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004012.step2.split-tender.json`
  - **TC-004013** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004013.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004013.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004013.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004013.step3.timeout-reversal.json`
  - **TC-004014** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004014.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004014.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004014.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004014.step3.purchase.json`
  - **TC-004015** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004015.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004015.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004015.step2.timeout-reversal.json`
  - **TC-004016** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004016.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004016.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004016.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004016.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004016.step4.timeout-reversal.json`
  - **TC-004017** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004017.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004017.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004017.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004017.step3.totals.json`
  - **TC-004018** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004018.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004018.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004018.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004018.step3.totals.json`
  - **TC-004019** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004019.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004019.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004019.step2.totals.json`
  - **TC-004022** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004022.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004024** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004024.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004025** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004025.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004026** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004026.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004037** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004037.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004038** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004038.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004039** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004039.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004439** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip — TC-004439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004439.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004040** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004040.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004041** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004041.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004042** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004042.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004044** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004044.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004045** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004045.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004046** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004046.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004047** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004047.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004048** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004048.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004050** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004050.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004051.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004058** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004058.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004059** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004059.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004060** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004060.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004062** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004062.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004063** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004063.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004063.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004063.step2.reversal.json`
  - **TC-004064** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004064.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004064.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004064.step2.timeout-reversal.json`
  - **TC-004065** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004065.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004065.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004065.step2.void.json`
  - **TC-004066** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004066.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004066.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004066.step2.timeout-reversal.json`
  - **TC-004067** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004067.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004067.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004067.step2.split-tender.json`
  - **TC-004068** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004068.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004068.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004068.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004068.step3.timeout-reversal.json`
  - **TC-004069** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004069.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004069.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004069.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004069.step3.purchase.json`
  - **TC-004070** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004070.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004070.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004070.step2.timeout-reversal.json`
  - **TC-004071** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004071.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004071.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004071.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004071.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004071.step4.timeout-reversal.json`
  - **TC-004072** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004072.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004072.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004072.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004072.step3.totals.json`
  - **TC-004073** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004073.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004073.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004073.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004073.step3.totals.json`
  - **TC-004074** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004074.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004074.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004074.step2.totals.json`
  - **TC-004077** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004077.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004079** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004079.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004080** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip — TC-004080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004080.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004161** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004161.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004162** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004163** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004163.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004165** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004165.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004166** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004166.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004167** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004167.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004168** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004168.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004169** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004169.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004171** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004171.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004172** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004172.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004179** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004179.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004180** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004180.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004181** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004181.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004182** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004182.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004183** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004183.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004183.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004183.step2.reversal.json`
  - **TC-004184** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004184.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004184.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004184.step2.timeout-reversal.json`
  - **TC-004185** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004185.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004185.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004185.step2.void.json`
  - **TC-004186** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004186.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004186.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004186.step2.timeout-reversal.json`
  - **TC-004187** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004187.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004187.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004187.step2.split-tender.json`
  - **TC-004188** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004188.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004188.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004188.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004188.step3.timeout-reversal.json`
  - **TC-004189** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004189.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004189.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004189.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004189.step3.purchase.json`
  - **TC-004190** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004190.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004190.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004190.step2.timeout-reversal.json`
  - **TC-004191** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004191.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004191.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004191.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004191.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004191.step4.timeout-reversal.json`
  - **TC-004192** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004192.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004192.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004192.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004192.step3.totals.json`
  - **TC-004193** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004193.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004193.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004193.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004193.step3.totals.json`
  - **TC-004194** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004194.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004194.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004194.step2.totals.json`
  - **TC-004196** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004196.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004197** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004197.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004199** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004199.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004200** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback — TC-004200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004200.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004081** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004081.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004082** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004083** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004083.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004085** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004085.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004086** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004086.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004087** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004087.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004088** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004088.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004089** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004089.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004091** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004091.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004092** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004092.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004099** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004099.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004100** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004100.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004101** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004101.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004102** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004102.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004103** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004103.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004103.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004103.step2.reversal.json`
  - **TC-004104** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004104.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004104.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004104.step2.timeout-reversal.json`
  - **TC-004105** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004105.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004105.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-004105.step2.void.json`
  - **TC-004106** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004106.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004106.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004106.step2.timeout-reversal.json`
  - **TC-004107** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004107.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004107.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-004107.step2.split-tender.json`
  - **TC-004108** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004108.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004108.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004108.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004108.step3.timeout-reversal.json`
  - **TC-004109** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004109.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004109.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004109.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-004109.step3.purchase.json`
  - **TC-004110** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004110.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004110.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004110.step2.timeout-reversal.json`
  - **TC-004111** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004111.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004111.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004111.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004111.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004111.step4.timeout-reversal.json`
  - **TC-004112** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004112.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004112.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-004112.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004112.step3.totals.json`
  - **TC-004113** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004113.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004113.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-004113.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004113.step3.totals.json`
  - **TC-004114** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004114.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-004114.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004114.step2.totals.json`
  - **TC-004117** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004117.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004119** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004119.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004120** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004120.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004433** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe — TC-004433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004433.json` — 3 segments, 20 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 141` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004379** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004379.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004380** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004380.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004381** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004381.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004382** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004382.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004382.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004382.step2.void-return.json`
  - **TC-004383** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004383.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004383.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004383.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004383.step3.totals.json`
  - **TC-004384** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004384.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004384.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004384.step2.totals.json`
  - **TC-004385** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe — TC-004385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004385.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004393** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004393.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004394** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004394.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004395** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004395.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004396** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004396.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004396.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004396.step2.void-return.json`
  - **TC-004397** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004397.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004397.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004397.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004397.step3.totals.json`
  - **TC-004398** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004398.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004398.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004398.step2.totals.json`
  - **TC-004399** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-004399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004399.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004356** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004356.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004357** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004357.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004358** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004358.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004359** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004359.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004359.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004359.step2.void-return.json`
  - **TC-004360** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004360.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004360.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004360.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004360.step3.totals.json`
  - **TC-004361** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004361.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004361.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004361.step2.totals.json`
  - **TC-004362** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004362.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004436** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip — TC-004436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004436.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004364** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004364.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004365** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004365.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004366** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004366.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004367** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004367.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004367.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004367.step2.void-return.json`
  - **TC-004368** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004368.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004368.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004368.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004368.step3.totals.json`
  - **TC-004369** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004369.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004369.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004369.step2.totals.json`
  - **TC-004370** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004370.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004437** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip — TC-004437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004437.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004386** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004386.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004387** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004387.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004388** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004388.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004389** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004389.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004389.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004389.step2.void-return.json`
  - **TC-004390** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004390.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004390.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004390.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004390.step3.totals.json`
  - **TC-004391** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004391.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004391.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004391.step2.totals.json`
  - **TC-004392** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback — TC-004392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004392.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004372** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe — TC-004372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004372.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004373** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe — TC-004373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004373.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004374** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe — TC-004374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004374.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-004375** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe — TC-004375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004375.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004375.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004375.step2.void-return.json`
  - **TC-004376** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe — TC-004376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004376.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004376.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-004376.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-004376.step3.totals.json`
  - **TC-004377** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe — TC-004377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-004377.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-004377.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-004377.step2.totals.json`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-PULSE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
