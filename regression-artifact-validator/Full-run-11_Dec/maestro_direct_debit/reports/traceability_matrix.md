# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-7d0c00a36b` · Filter `full-atl105` · Selection `{"network": ["MAESTRO_DIRECT"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:16:12.243129+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:16:14.091370+00:00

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
| Total scenarios / test cases | 174 / 398 |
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
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013496 |  | PASS | test_data/TD-TC-013496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013497 |  | PASS | test_data/TD-TC-013497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013498 |  | PASS | test_data/TD-TC-013498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013499 |  | PASS | test_data/TD-TC-013499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013500 |  | PASS | step 1: test_data/TD-TC-013500.step1.auth-only.json; step 2: test_data/TD-TC-013500.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013501 |  | PASS | step 1: test_data/TD-TC-013501.step1.auth-only.json; step 2: test_data/TD-TC-013501.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013502 |  | PASS | step 1: test_data/TD-TC-013502.step1.auth-only.json; step 2: test_data/TD-TC-013502.step2.completion.json; step 3: test_data/TD-TC-013502.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013503 |  | PASS | step 1: test_data/TD-TC-013503.step1.auth-only.json; step 2: test_data/TD-TC-013503.step2.completion.json; step 3: test_data/TD-TC-013503.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013504 |  | PASS | step 1: test_data/TD-TC-013504.step1.auth-only.json; step 2: test_data/TD-TC-013504.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013505 |  | PASS | step 1: test_data/TD-TC-013505.step1.auth-only.json; step 2: test_data/TD-TC-013505.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013506 |  | PASS | step 1: test_data/TD-TC-013506.step1.auth-only.json; step 2: test_data/TD-TC-013506.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013507 |  | PASS | step 1: test_data/TD-TC-013507.step1.auth-only.json; step 2: test_data/TD-TC-013507.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013508 |  | PASS | step 1: test_data/TD-TC-013508.step1.auth-only.json; step 2: test_data/TD-TC-013508.step2.cancellation.json; step 3: test_data/TD-TC-013508.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013509 |  | PASS | step 1: test_data/TD-TC-013509.step1.auth-only.json; step 2: test_data/TD-TC-013509.step2.cancellation.json; step 3: test_data/TD-TC-013509.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013510 |  | PASS | step 1: test_data/TD-TC-013510.step1.auth-only.json; step 2: test_data/TD-TC-013510.step2.completion.json; step 3: test_data/TD-TC-013510.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013511 |  | PASS | step 1: test_data/TD-TC-013511.step1.auth-only.json; step 2: test_data/TD-TC-013511.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013512 |  | PASS | step 1: test_data/TD-TC-013512.step1.auth-only.json; step 2: test_data/TD-TC-013512.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013513 |  | PASS | test_data/TD-TC-013513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013532 |  | PASS | test_data/TD-TC-013532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013533 |  | PASS | test_data/TD-TC-013533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013534 |  | PASS | test_data/TD-TC-013534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013535 |  | PASS | test_data/TD-TC-013535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013536 |  | PASS | step 1: test_data/TD-TC-013536.step1.auth-only.json; step 2: test_data/TD-TC-013536.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013537 |  | PASS | step 1: test_data/TD-TC-013537.step1.auth-only.json; step 2: test_data/TD-TC-013537.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013538 |  | PASS | step 1: test_data/TD-TC-013538.step1.auth-only.json; step 2: test_data/TD-TC-013538.step2.completion.json; step 3: test_data/TD-TC-013538.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013539 |  | PASS | step 1: test_data/TD-TC-013539.step1.auth-only.json; step 2: test_data/TD-TC-013539.step2.completion.json; step 3: test_data/TD-TC-013539.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013540 |  | PASS | step 1: test_data/TD-TC-013540.step1.auth-only.json; step 2: test_data/TD-TC-013540.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013541 |  | PASS | step 1: test_data/TD-TC-013541.step1.auth-only.json; step 2: test_data/TD-TC-013541.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013542 |  | PASS | step 1: test_data/TD-TC-013542.step1.auth-only.json; step 2: test_data/TD-TC-013542.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013543 |  | PASS | step 1: test_data/TD-TC-013543.step1.auth-only.json; step 2: test_data/TD-TC-013543.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013544 |  | PASS | step 1: test_data/TD-TC-013544.step1.auth-only.json; step 2: test_data/TD-TC-013544.step2.cancellation.json; step 3: test_data/TD-TC-013544.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013545 |  | PASS | step 1: test_data/TD-TC-013545.step1.auth-only.json; step 2: test_data/TD-TC-013545.step2.cancellation.json; step 3: test_data/TD-TC-013545.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013546 |  | PASS | step 1: test_data/TD-TC-013546.step1.auth-only.json; step 2: test_data/TD-TC-013546.step2.completion.json; step 3: test_data/TD-TC-013546.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013547 |  | PASS | step 1: test_data/TD-TC-013547.step1.auth-only.json; step 2: test_data/TD-TC-013547.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013548 |  | PASS | step 1: test_data/TD-TC-013548.step1.auth-only.json; step 2: test_data/TD-TC-013548.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013549 |  | PASS | test_data/TD-TC-013549.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013436 |  | PASS | test_data/TD-TC-013436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013437 |  | PASS | test_data/TD-TC-013437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013438 |  | PASS | test_data/TD-TC-013438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013439 |  | PASS | test_data/TD-TC-013439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013440 |  | PASS | step 1: test_data/TD-TC-013440.step1.auth-only.json; step 2: test_data/TD-TC-013440.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013441 |  | PASS | step 1: test_data/TD-TC-013441.step1.auth-only.json; step 2: test_data/TD-TC-013441.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013442 |  | PASS | step 1: test_data/TD-TC-013442.step1.auth-only.json; step 2: test_data/TD-TC-013442.step2.completion.json; step 3: test_data/TD-TC-013442.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013443 |  | PASS | step 1: test_data/TD-TC-013443.step1.auth-only.json; step 2: test_data/TD-TC-013443.step2.completion.json; step 3: test_data/TD-TC-013443.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013444 |  | PASS | step 1: test_data/TD-TC-013444.step1.auth-only.json; step 2: test_data/TD-TC-013444.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013445 |  | PASS | step 1: test_data/TD-TC-013445.step1.auth-only.json; step 2: test_data/TD-TC-013445.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013446 |  | PASS | step 1: test_data/TD-TC-013446.step1.auth-only.json; step 2: test_data/TD-TC-013446.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013447 |  | PASS | step 1: test_data/TD-TC-013447.step1.auth-only.json; step 2: test_data/TD-TC-013447.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013448 |  | PASS | step 1: test_data/TD-TC-013448.step1.auth-only.json; step 2: test_data/TD-TC-013448.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013449 |  | PASS | step 1: test_data/TD-TC-013449.step1.auth-only.json; step 2: test_data/TD-TC-013449.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013450 |  | PASS | step 1: test_data/TD-TC-013450.step1.auth-only.json; step 2: test_data/TD-TC-013450.step2.cancellation.json; step 3: test_data/TD-TC-013450.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013451 |  | PASS | step 1: test_data/TD-TC-013451.step1.auth-only.json; step 2: test_data/TD-TC-013451.step2.cancellation.json; step 3: test_data/TD-TC-013451.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013452 |  | PASS | step 1: test_data/TD-TC-013452.step1.auth-only.json; step 2: test_data/TD-TC-013452.step2.completion.json; step 3: test_data/TD-TC-013452.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013453 |  | PASS | step 1: test_data/TD-TC-013453.step1.auth-only.json; step 2: test_data/TD-TC-013453.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013454 |  | PASS | test_data/TD-TC-013454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013455 |  | PASS | step 1: test_data/TD-TC-013455.step1.auth-only.json; step 2: test_data/TD-TC-013455.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013636 |  | PASS | test_data/TD-TC-013636.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013457 |  | PASS | test_data/TD-TC-013457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013458 |  | PASS | test_data/TD-TC-013458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013459 |  | PASS | test_data/TD-TC-013459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013460 |  | PASS | test_data/TD-TC-013460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013461 |  | PASS | step 1: test_data/TD-TC-013461.step1.auth-only.json; step 2: test_data/TD-TC-013461.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013462 |  | PASS | step 1: test_data/TD-TC-013462.step1.auth-only.json; step 2: test_data/TD-TC-013462.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013463 |  | PASS | step 1: test_data/TD-TC-013463.step1.auth-only.json; step 2: test_data/TD-TC-013463.step2.completion.json; step 3: test_data/TD-TC-013463.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013464 |  | PASS | step 1: test_data/TD-TC-013464.step1.auth-only.json; step 2: test_data/TD-TC-013464.step2.completion.json; step 3: test_data/TD-TC-013464.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013465 |  | PASS | step 1: test_data/TD-TC-013465.step1.auth-only.json; step 2: test_data/TD-TC-013465.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013466 |  | PASS | step 1: test_data/TD-TC-013466.step1.auth-only.json; step 2: test_data/TD-TC-013466.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013467 |  | PASS | step 1: test_data/TD-TC-013467.step1.auth-only.json; step 2: test_data/TD-TC-013467.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013468 |  | PASS | step 1: test_data/TD-TC-013468.step1.auth-only.json; step 2: test_data/TD-TC-013468.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013469 |  | PASS | step 1: test_data/TD-TC-013469.step1.auth-only.json; step 2: test_data/TD-TC-013469.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013470 |  | PASS | step 1: test_data/TD-TC-013470.step1.auth-only.json; step 2: test_data/TD-TC-013470.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013471 |  | PASS | step 1: test_data/TD-TC-013471.step1.auth-only.json; step 2: test_data/TD-TC-013471.step2.cancellation.json; step 3: test_data/TD-TC-013471.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013472 |  | PASS | step 1: test_data/TD-TC-013472.step1.auth-only.json; step 2: test_data/TD-TC-013472.step2.cancellation.json; step 3: test_data/TD-TC-013472.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013473 |  | PASS | step 1: test_data/TD-TC-013473.step1.auth-only.json; step 2: test_data/TD-TC-013473.step2.completion.json; step 3: test_data/TD-TC-013473.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013474 |  | PASS | step 1: test_data/TD-TC-013474.step1.auth-only.json; step 2: test_data/TD-TC-013474.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013475 |  | PASS | test_data/TD-TC-013475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013476 |  | PASS | step 1: test_data/TD-TC-013476.step1.auth-only.json; step 2: test_data/TD-TC-013476.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013626 |  | PASS | test_data/TD-TC-013626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013634 |  | PASS | test_data/TD-TC-013634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013514 |  | PASS | test_data/TD-TC-013514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013515 |  | PASS | test_data/TD-TC-013515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013516 |  | PASS | test_data/TD-TC-013516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013517 |  | PASS | test_data/TD-TC-013517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013518 |  | PASS | step 1: test_data/TD-TC-013518.step1.auth-only.json; step 2: test_data/TD-TC-013518.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013519 |  | PASS | step 1: test_data/TD-TC-013519.step1.auth-only.json; step 2: test_data/TD-TC-013519.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013520 |  | PASS | step 1: test_data/TD-TC-013520.step1.auth-only.json; step 2: test_data/TD-TC-013520.step2.completion.json; step 3: test_data/TD-TC-013520.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013521 |  | PASS | step 1: test_data/TD-TC-013521.step1.auth-only.json; step 2: test_data/TD-TC-013521.step2.completion.json; step 3: test_data/TD-TC-013521.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013522 |  | PASS | step 1: test_data/TD-TC-013522.step1.auth-only.json; step 2: test_data/TD-TC-013522.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013523 |  | PASS | step 1: test_data/TD-TC-013523.step1.auth-only.json; step 2: test_data/TD-TC-013523.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013524 |  | PASS | step 1: test_data/TD-TC-013524.step1.auth-only.json; step 2: test_data/TD-TC-013524.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013525 |  | PASS | step 1: test_data/TD-TC-013525.step1.auth-only.json; step 2: test_data/TD-TC-013525.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013526 |  | PASS | step 1: test_data/TD-TC-013526.step1.auth-only.json; step 2: test_data/TD-TC-013526.step2.cancellation.json; step 3: test_data/TD-TC-013526.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013527 |  | PASS | step 1: test_data/TD-TC-013527.step1.auth-only.json; step 2: test_data/TD-TC-013527.step2.cancellation.json; step 3: test_data/TD-TC-013527.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013528 |  | PASS | step 1: test_data/TD-TC-013528.step1.auth-only.json; step 2: test_data/TD-TC-013528.step2.completion.json; step 3: test_data/TD-TC-013528.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013529 |  | PASS | step 1: test_data/TD-TC-013529.step1.auth-only.json; step 2: test_data/TD-TC-013529.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013530 |  | PASS | step 1: test_data/TD-TC-013530.step1.auth-only.json; step 2: test_data/TD-TC-013530.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013531 |  | PASS | test_data/TD-TC-013531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013478 |  | PASS | test_data/TD-TC-013478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013479 |  | PASS | test_data/TD-TC-013479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013480 |  | PASS | test_data/TD-TC-013480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013481 |  | PASS | test_data/TD-TC-013481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013482 |  | PASS | step 1: test_data/TD-TC-013482.step1.auth-only.json; step 2: test_data/TD-TC-013482.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013483 |  | PASS | step 1: test_data/TD-TC-013483.step1.auth-only.json; step 2: test_data/TD-TC-013483.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013484 |  | PASS | step 1: test_data/TD-TC-013484.step1.auth-only.json; step 2: test_data/TD-TC-013484.step2.completion.json; step 3: test_data/TD-TC-013484.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013485 |  | PASS | step 1: test_data/TD-TC-013485.step1.auth-only.json; step 2: test_data/TD-TC-013485.step2.completion.json; step 3: test_data/TD-TC-013485.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013486 |  | PASS | step 1: test_data/TD-TC-013486.step1.auth-only.json; step 2: test_data/TD-TC-013486.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013487 |  | PASS | step 1: test_data/TD-TC-013487.step1.auth-only.json; step 2: test_data/TD-TC-013487.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013488 |  | PASS | step 1: test_data/TD-TC-013488.step1.auth-only.json; step 2: test_data/TD-TC-013488.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013489 |  | PASS | step 1: test_data/TD-TC-013489.step1.auth-only.json; step 2: test_data/TD-TC-013489.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013490 |  | PASS | step 1: test_data/TD-TC-013490.step1.auth-only.json; step 2: test_data/TD-TC-013490.step2.cancellation.json; step 3: test_data/TD-TC-013490.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013491 |  | PASS | step 1: test_data/TD-TC-013491.step1.auth-only.json; step 2: test_data/TD-TC-013491.step2.cancellation.json; step 3: test_data/TD-TC-013491.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013492 |  | PASS | step 1: test_data/TD-TC-013492.step1.auth-only.json; step 2: test_data/TD-TC-013492.step2.completion.json; step 3: test_data/TD-TC-013492.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013493 |  | PASS | step 1: test_data/TD-TC-013493.step1.auth-only.json; step 2: test_data/TD-TC-013493.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013494 |  | PASS | step 1: test_data/TD-TC-013494.step1.auth-only.json; step 2: test_data/TD-TC-013494.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013611 |  | PASS | test_data/TD-TC-013611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013612 |  | PASS | test_data/TD-TC-013612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013613 |  | PASS | test_data/TD-TC-013613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013614 |  | PASS | step 1: test_data/TD-TC-013614.step1.balance-inquiry.json; step 2: test_data/TD-TC-013614.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013615 |  | PASS | test_data/TD-TC-013615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-013621 |  | PASS | test_data/TD-TC-013621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-013622 |  | PASS | test_data/TD-TC-013622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-013623 |  | PASS | test_data/TD-TC-013623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-013624 |  | PASS | step 1: test_data/TD-TC-013624.step1.balance-inquiry.json; step 2: test_data/TD-TC-013624.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-013625 |  | PASS | test_data/TD-TC-013625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013594 |  | PASS | test_data/TD-TC-013594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013595 |  | PASS | test_data/TD-TC-013595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013596 |  | PASS | test_data/TD-TC-013596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013597 |  | PASS | step 1: test_data/TD-TC-013597.step1.balance-inquiry.json; step 2: test_data/TD-TC-013597.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013598 |  | PASS | test_data/TD-TC-013598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013629 |  | PASS | test_data/TD-TC-013629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-013632 |  | PASS | test_data/TD-TC-013632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-013600 |  | PASS | test_data/TD-TC-013600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-013601 |  | PASS | test_data/TD-TC-013601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-013602 |  | PASS | test_data/TD-TC-013602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-013603 |  | PASS | step 1: test_data/TD-TC-013603.step1.balance-inquiry.json; step 2: test_data/TD-TC-013603.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-013604 |  | PASS | test_data/TD-TC-013604.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-013635 |  | PASS | test_data/TD-TC-013635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-013616 |  | PASS | test_data/TD-TC-013616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-013617 |  | PASS | test_data/TD-TC-013617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-013618 |  | PASS | test_data/TD-TC-013618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-013619 |  | PASS | step 1: test_data/TD-TC-013619.step1.balance-inquiry.json; step 2: test_data/TD-TC-013619.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-013620 |  | PASS | test_data/TD-TC-013620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-013606 |  | PASS | test_data/TD-TC-013606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-013607 |  | PASS | test_data/TD-TC-013607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-013608 |  | PASS | test_data/TD-TC-013608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-013609 |  | PASS | step 1: test_data/TD-TC-013609.step1.balance-inquiry.json; step 2: test_data/TD-TC-013609.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013315 |  | PASS | test_data/TD-TC-013315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013316 |  | PASS | test_data/TD-TC-013316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013317 |  | PASS | test_data/TD-TC-013317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013319 |  | PASS | test_data/TD-TC-013319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013320 |  | PASS | test_data/TD-TC-013320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013321 |  | PASS | test_data/TD-TC-013321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013322 |  | PASS | test_data/TD-TC-013322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013323 |  | PASS | test_data/TD-TC-013323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013325 |  | PASS | test_data/TD-TC-013325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013326 |  | PASS | test_data/TD-TC-013326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013333 |  | PASS | test_data/TD-TC-013333.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013334 |  | PASS | test_data/TD-TC-013334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013335 |  | PASS | test_data/TD-TC-013335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013336 |  | PASS | test_data/TD-TC-013336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013337 |  | PASS | test_data/TD-TC-013337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013338 |  | PASS | step 1: test_data/TD-TC-013338.step1.purchase.json; step 2: test_data/TD-TC-013338.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013339 |  | PASS | step 1: test_data/TD-TC-013339.step1.purchase.json; step 2: test_data/TD-TC-013339.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013340 |  | PASS | step 1: test_data/TD-TC-013340.step1.purchase.json; step 2: test_data/TD-TC-013340.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013341 |  | PASS | step 1: test_data/TD-TC-013341.step1.purchase.json; step 2: test_data/TD-TC-013341.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013342 |  | PASS | step 1: test_data/TD-TC-013342.step1.purchase.json; step 2: test_data/TD-TC-013342.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013343 |  | PASS | step 1: test_data/TD-TC-013343.step1.purchase.json; step 2: test_data/TD-TC-013343.step2.timeout-reversal.json; step 3: test_data/TD-TC-013343.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013344 |  | PASS | step 1: test_data/TD-TC-013344.step1.purchase.json; step 2: test_data/TD-TC-013344.step2.timeout-reversal.json; step 3: test_data/TD-TC-013344.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013345 |  | PASS | step 1: test_data/TD-TC-013345.step1.purchase.json; step 2: test_data/TD-TC-013345.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013346 |  | PASS | step 1: test_data/TD-TC-013346.step1.purchase.json; step 2: test_data/TD-TC-013346.step2.timeout-reversal.json; step 3: test_data/TD-TC-013346.step3.timeout-reversal.json; step 4: test_data/TD-TC-013346.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013347 |  | PASS | step 1: test_data/TD-TC-013347.step1.purchase.json; step 2: test_data/TD-TC-013347.step2.reversal.json; step 3: test_data/TD-TC-013347.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013348 |  | PASS | step 1: test_data/TD-TC-013348.step1.purchase.json; step 2: test_data/TD-TC-013348.step2.timeout-reversal.json; step 3: test_data/TD-TC-013348.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013349 |  | PASS | step 1: test_data/TD-TC-013349.step1.purchase.json; step 2: test_data/TD-TC-013349.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013351 |  | PASS | test_data/TD-TC-013351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013352 |  | PASS | test_data/TD-TC-013352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013354 |  | PASS | test_data/TD-TC-013354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013395 |  | PASS | test_data/TD-TC-013395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013396 |  | PASS | test_data/TD-TC-013396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013397 |  | PASS | test_data/TD-TC-013397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013399 |  | PASS | test_data/TD-TC-013399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013400 |  | PASS | test_data/TD-TC-013400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013401 |  | PASS | test_data/TD-TC-013401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013402 |  | PASS | test_data/TD-TC-013402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013403 |  | PASS | test_data/TD-TC-013403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013405 |  | PASS | test_data/TD-TC-013405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013406 |  | PASS | test_data/TD-TC-013406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013413 |  | PASS | test_data/TD-TC-013413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013414 |  | PASS | test_data/TD-TC-013414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013415 |  | PASS | test_data/TD-TC-013415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013416 |  | PASS | test_data/TD-TC-013416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013417 |  | PASS | test_data/TD-TC-013417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013418 |  | PASS | test_data/TD-TC-013418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013419 |  | PASS | step 1: test_data/TD-TC-013419.step1.purchase.json; step 2: test_data/TD-TC-013419.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013420 |  | PASS | step 1: test_data/TD-TC-013420.step1.purchase.json; step 2: test_data/TD-TC-013420.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013421 |  | PASS | step 1: test_data/TD-TC-013421.step1.purchase.json; step 2: test_data/TD-TC-013421.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013422 |  | PASS | step 1: test_data/TD-TC-013422.step1.purchase.json; step 2: test_data/TD-TC-013422.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013423 |  | PASS | step 1: test_data/TD-TC-013423.step1.purchase.json; step 2: test_data/TD-TC-013423.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013424 |  | PASS | step 1: test_data/TD-TC-013424.step1.purchase.json; step 2: test_data/TD-TC-013424.step2.timeout-reversal.json; step 3: test_data/TD-TC-013424.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013425 |  | PASS | step 1: test_data/TD-TC-013425.step1.purchase.json; step 2: test_data/TD-TC-013425.step2.timeout-reversal.json; step 3: test_data/TD-TC-013425.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013426 |  | PASS | step 1: test_data/TD-TC-013426.step1.purchase.json; step 2: test_data/TD-TC-013426.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013427 |  | PASS | step 1: test_data/TD-TC-013427.step1.purchase.json; step 2: test_data/TD-TC-013427.step2.timeout-reversal.json; step 3: test_data/TD-TC-013427.step3.timeout-reversal.json; step 4: test_data/TD-TC-013427.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013428 |  | PASS | step 1: test_data/TD-TC-013428.step1.purchase.json; step 2: test_data/TD-TC-013428.step2.reversal.json; step 3: test_data/TD-TC-013428.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013429 |  | PASS | step 1: test_data/TD-TC-013429.step1.purchase.json; step 2: test_data/TD-TC-013429.step2.timeout-reversal.json; step 3: test_data/TD-TC-013429.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013430 |  | PASS | step 1: test_data/TD-TC-013430.step1.purchase.json; step 2: test_data/TD-TC-013430.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013432 |  | PASS | test_data/TD-TC-013432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013433 |  | PASS | test_data/TD-TC-013433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013435 |  | PASS | test_data/TD-TC-013435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013186 |  | PASS | test_data/TD-TC-013186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013187 |  | PASS | test_data/TD-TC-013187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013188 |  | PASS | test_data/TD-TC-013188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013189 |  | PASS | test_data/TD-TC-013189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013190 |  | PASS | test_data/TD-TC-013190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013191 |  | PASS | test_data/TD-TC-013191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013192 |  | PASS | test_data/TD-TC-013192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013193 |  | PASS | test_data/TD-TC-013193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013194 |  | PASS | test_data/TD-TC-013194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013195 |  | PASS | test_data/TD-TC-013195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013196 |  | PASS | test_data/TD-TC-013196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013197 |  | PASS | test_data/TD-TC-013197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013198 |  | PASS | test_data/TD-TC-013198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013199 |  | PASS | test_data/TD-TC-013199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013200 |  | PASS | test_data/TD-TC-013200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013201 |  | PASS | test_data/TD-TC-013201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013202 |  | PASS | test_data/TD-TC-013202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013203 |  | PASS | test_data/TD-TC-013203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013204 |  | PASS | test_data/TD-TC-013204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013205 |  | PASS | test_data/TD-TC-013205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013206 |  | PASS | test_data/TD-TC-013206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013207 |  | PASS | test_data/TD-TC-013207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013208 |  | PASS | test_data/TD-TC-013208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013209 |  | PASS | test_data/TD-TC-013209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013210 |  | PASS | test_data/TD-TC-013210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013211 |  | PASS | test_data/TD-TC-013211.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013212 |  | PASS | test_data/TD-TC-013212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013213 |  | PASS | test_data/TD-TC-013213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013214 |  | PASS | step 1: test_data/TD-TC-013214.step1.purchase.json; step 2: test_data/TD-TC-013214.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013215 |  | PASS | step 1: test_data/TD-TC-013215.step1.purchase.json; step 2: test_data/TD-TC-013215.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013216 |  | PASS | step 1: test_data/TD-TC-013216.step1.purchase.json; step 2: test_data/TD-TC-013216.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013217 |  | PASS | step 1: test_data/TD-TC-013217.step1.purchase.json; step 2: test_data/TD-TC-013217.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013218 |  | PASS | step 1: test_data/TD-TC-013218.step1.purchase.json; step 2: test_data/TD-TC-013218.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013219 |  | PASS | step 1: test_data/TD-TC-013219.step1.purchase.json; step 2: test_data/TD-TC-013219.step2.timeout-reversal.json; step 3: test_data/TD-TC-013219.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013220 |  | PASS | step 1: test_data/TD-TC-013220.step1.purchase.json; step 2: test_data/TD-TC-013220.step2.timeout-reversal.json; step 3: test_data/TD-TC-013220.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013221 |  | PASS | step 1: test_data/TD-TC-013221.step1.purchase.json; step 2: test_data/TD-TC-013221.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013222 |  | PASS | step 1: test_data/TD-TC-013222.step1.purchase.json; step 2: test_data/TD-TC-013222.step2.timeout-reversal.json; step 3: test_data/TD-TC-013222.step3.timeout-reversal.json; step 4: test_data/TD-TC-013222.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013223 |  | PASS | step 1: test_data/TD-TC-013223.step1.purchase.json; step 2: test_data/TD-TC-013223.step2.reversal.json; step 3: test_data/TD-TC-013223.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013224 |  | PASS | step 1: test_data/TD-TC-013224.step1.purchase.json; step 2: test_data/TD-TC-013224.step2.timeout-reversal.json; step 3: test_data/TD-TC-013224.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013225 |  | PASS | step 1: test_data/TD-TC-013225.step1.purchase.json; step 2: test_data/TD-TC-013225.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013226 |  | PASS | test_data/TD-TC-013226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013228 |  | PASS | test_data/TD-TC-013228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013229 |  | PASS | test_data/TD-TC-013229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013230 |  | PASS | test_data/TD-TC-013230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013231 |  | PASS | test_data/TD-TC-013231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013232 |  | PASS | test_data/TD-TC-013232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013233 |  | PASS | test_data/TD-TC-013233.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013633 |  | PASS | test_data/TD-TC-013633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013234 |  | PASS | test_data/TD-TC-013234.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013235 |  | PASS | test_data/TD-TC-013235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013236 |  | PASS | test_data/TD-TC-013236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013237 |  | PASS | test_data/TD-TC-013237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013238 |  | PASS | test_data/TD-TC-013238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013239 |  | PASS | test_data/TD-TC-013239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013240 |  | PASS | test_data/TD-TC-013240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013241 |  | PASS | test_data/TD-TC-013241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013242 |  | PASS | test_data/TD-TC-013242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013243 |  | PASS | test_data/TD-TC-013243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013244 |  | PASS | test_data/TD-TC-013244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013245 |  | PASS | test_data/TD-TC-013245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013246 |  | PASS | test_data/TD-TC-013246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013247 |  | PASS | test_data/TD-TC-013247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013248 |  | PASS | test_data/TD-TC-013248.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013249 |  | PASS | test_data/TD-TC-013249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013250 |  | PASS | test_data/TD-TC-013250.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013251 |  | PASS | test_data/TD-TC-013251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013252 |  | PASS | test_data/TD-TC-013252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013253 |  | PASS | test_data/TD-TC-013253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013254 |  | PASS | test_data/TD-TC-013254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013255 |  | PASS | test_data/TD-TC-013255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013256 |  | PASS | test_data/TD-TC-013256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013257 |  | PASS | test_data/TD-TC-013257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013258 |  | PASS | step 1: test_data/TD-TC-013258.step1.purchase.json; step 2: test_data/TD-TC-013258.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013259 |  | PASS | step 1: test_data/TD-TC-013259.step1.purchase.json; step 2: test_data/TD-TC-013259.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013260 |  | PASS | step 1: test_data/TD-TC-013260.step1.purchase.json; step 2: test_data/TD-TC-013260.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013261 |  | PASS | step 1: test_data/TD-TC-013261.step1.purchase.json; step 2: test_data/TD-TC-013261.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013262 |  | PASS | step 1: test_data/TD-TC-013262.step1.purchase.json; step 2: test_data/TD-TC-013262.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013263 |  | PASS | step 1: test_data/TD-TC-013263.step1.purchase.json; step 2: test_data/TD-TC-013263.step2.timeout-reversal.json; step 3: test_data/TD-TC-013263.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013264 |  | PASS | step 1: test_data/TD-TC-013264.step1.purchase.json; step 2: test_data/TD-TC-013264.step2.timeout-reversal.json; step 3: test_data/TD-TC-013264.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013265 |  | PASS | step 1: test_data/TD-TC-013265.step1.purchase.json; step 2: test_data/TD-TC-013265.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013266 |  | PASS | step 1: test_data/TD-TC-013266.step1.purchase.json; step 2: test_data/TD-TC-013266.step2.timeout-reversal.json; step 3: test_data/TD-TC-013266.step3.timeout-reversal.json; step 4: test_data/TD-TC-013266.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013267 |  | PASS | step 1: test_data/TD-TC-013267.step1.purchase.json; step 2: test_data/TD-TC-013267.step2.reversal.json; step 3: test_data/TD-TC-013267.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013268 |  | PASS | step 1: test_data/TD-TC-013268.step1.purchase.json; step 2: test_data/TD-TC-013268.step2.timeout-reversal.json; step 3: test_data/TD-TC-013268.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013269 |  | PASS | step 1: test_data/TD-TC-013269.step1.purchase.json; step 2: test_data/TD-TC-013269.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013270 |  | PASS | test_data/TD-TC-013270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013272 |  | PASS | test_data/TD-TC-013272.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013273 |  | PASS | test_data/TD-TC-013273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013274 |  | PASS | test_data/TD-TC-013274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013355 |  | PASS | test_data/TD-TC-013355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013356 |  | PASS | test_data/TD-TC-013356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013357 |  | PASS | test_data/TD-TC-013357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013359 |  | PASS | test_data/TD-TC-013359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013360 |  | PASS | test_data/TD-TC-013360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013361 |  | PASS | test_data/TD-TC-013361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013362 |  | PASS | test_data/TD-TC-013362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013363 |  | PASS | test_data/TD-TC-013363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013365 |  | PASS | test_data/TD-TC-013365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013366 |  | PASS | test_data/TD-TC-013366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013373 |  | PASS | test_data/TD-TC-013373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013374 |  | PASS | test_data/TD-TC-013374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013375 |  | PASS | test_data/TD-TC-013375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013376 |  | PASS | test_data/TD-TC-013376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013377 |  | PASS | test_data/TD-TC-013377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013378 |  | PASS | step 1: test_data/TD-TC-013378.step1.purchase.json; step 2: test_data/TD-TC-013378.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013379 |  | PASS | step 1: test_data/TD-TC-013379.step1.purchase.json; step 2: test_data/TD-TC-013379.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013380 |  | PASS | step 1: test_data/TD-TC-013380.step1.purchase.json; step 2: test_data/TD-TC-013380.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013381 |  | PASS | step 1: test_data/TD-TC-013381.step1.purchase.json; step 2: test_data/TD-TC-013381.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013382 |  | PASS | step 1: test_data/TD-TC-013382.step1.purchase.json; step 2: test_data/TD-TC-013382.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013383 |  | PASS | step 1: test_data/TD-TC-013383.step1.purchase.json; step 2: test_data/TD-TC-013383.step2.timeout-reversal.json; step 3: test_data/TD-TC-013383.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013384 |  | PASS | step 1: test_data/TD-TC-013384.step1.purchase.json; step 2: test_data/TD-TC-013384.step2.timeout-reversal.json; step 3: test_data/TD-TC-013384.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013385 |  | PASS | step 1: test_data/TD-TC-013385.step1.purchase.json; step 2: test_data/TD-TC-013385.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013386 |  | PASS | step 1: test_data/TD-TC-013386.step1.purchase.json; step 2: test_data/TD-TC-013386.step2.timeout-reversal.json; step 3: test_data/TD-TC-013386.step3.timeout-reversal.json; step 4: test_data/TD-TC-013386.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013387 |  | PASS | step 1: test_data/TD-TC-013387.step1.purchase.json; step 2: test_data/TD-TC-013387.step2.reversal.json; step 3: test_data/TD-TC-013387.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013388 |  | PASS | step 1: test_data/TD-TC-013388.step1.purchase.json; step 2: test_data/TD-TC-013388.step2.timeout-reversal.json; step 3: test_data/TD-TC-013388.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013389 |  | PASS | step 1: test_data/TD-TC-013389.step1.purchase.json; step 2: test_data/TD-TC-013389.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013391 |  | PASS | test_data/TD-TC-013391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013392 |  | PASS | test_data/TD-TC-013392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-013394 |  | PASS | test_data/TD-TC-013394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013275 |  | PASS | test_data/TD-TC-013275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013276 |  | PASS | test_data/TD-TC-013276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013277 |  | PASS | test_data/TD-TC-013277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013279 |  | PASS | test_data/TD-TC-013279.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013280 |  | PASS | test_data/TD-TC-013280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013281 |  | PASS | test_data/TD-TC-013281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013282 |  | PASS | test_data/TD-TC-013282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013283 |  | PASS | test_data/TD-TC-013283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013285 |  | PASS | test_data/TD-TC-013285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013286 |  | PASS | test_data/TD-TC-013286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013293 |  | PASS | test_data/TD-TC-013293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013294 |  | PASS | test_data/TD-TC-013294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013295 |  | PASS | test_data/TD-TC-013295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013296 |  | PASS | test_data/TD-TC-013296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013297 |  | PASS | test_data/TD-TC-013297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013298 |  | PASS | step 1: test_data/TD-TC-013298.step1.purchase.json; step 2: test_data/TD-TC-013298.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013299 |  | PASS | step 1: test_data/TD-TC-013299.step1.purchase.json; step 2: test_data/TD-TC-013299.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013300 |  | PASS | step 1: test_data/TD-TC-013300.step1.purchase.json; step 2: test_data/TD-TC-013300.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013301 |  | PASS | step 1: test_data/TD-TC-013301.step1.purchase.json; step 2: test_data/TD-TC-013301.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013302 |  | PASS | step 1: test_data/TD-TC-013302.step1.purchase.json; step 2: test_data/TD-TC-013302.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013303 |  | PASS | step 1: test_data/TD-TC-013303.step1.purchase.json; step 2: test_data/TD-TC-013303.step2.timeout-reversal.json; step 3: test_data/TD-TC-013303.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013304 |  | PASS | step 1: test_data/TD-TC-013304.step1.purchase.json; step 2: test_data/TD-TC-013304.step2.timeout-reversal.json; step 3: test_data/TD-TC-013304.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013305 |  | PASS | step 1: test_data/TD-TC-013305.step1.purchase.json; step 2: test_data/TD-TC-013305.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013306 |  | PASS | step 1: test_data/TD-TC-013306.step1.purchase.json; step 2: test_data/TD-TC-013306.step2.timeout-reversal.json; step 3: test_data/TD-TC-013306.step3.timeout-reversal.json; step 4: test_data/TD-TC-013306.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013307 |  | PASS | step 1: test_data/TD-TC-013307.step1.purchase.json; step 2: test_data/TD-TC-013307.step2.reversal.json; step 3: test_data/TD-TC-013307.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013308 |  | PASS | step 1: test_data/TD-TC-013308.step1.purchase.json; step 2: test_data/TD-TC-013308.step2.timeout-reversal.json; step 3: test_data/TD-TC-013308.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013309 |  | PASS | step 1: test_data/TD-TC-013309.step1.purchase.json; step 2: test_data/TD-TC-013309.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013312 |  | PASS | test_data/TD-TC-013312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013314 |  | PASS | test_data/TD-TC-013314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013627 |  | PASS | test_data/TD-TC-013627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013573 |  | PASS | test_data/TD-TC-013573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013574 |  | PASS | test_data/TD-TC-013574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013575 |  | PASS | test_data/TD-TC-013575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013576 |  | PASS | step 1: test_data/TD-TC-013576.step1.return.json; step 2: test_data/TD-TC-013576.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013577 |  | PASS | step 1: test_data/TD-TC-013577.step1.return.json; step 2: test_data/TD-TC-013577.step2.void-return.json; step 3: test_data/TD-TC-013577.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013578 |  | PASS | step 1: test_data/TD-TC-013578.step1.return.json; step 2: test_data/TD-TC-013578.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013579 |  | PASS | test_data/TD-TC-013579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013587 |  | PASS | test_data/TD-TC-013587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013588 |  | PASS | test_data/TD-TC-013588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013589 |  | PASS | test_data/TD-TC-013589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013590 |  | PASS | step 1: test_data/TD-TC-013590.step1.return.json; step 2: test_data/TD-TC-013590.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013591 |  | PASS | step 1: test_data/TD-TC-013591.step1.return.json; step 2: test_data/TD-TC-013591.step2.void-return.json; step 3: test_data/TD-TC-013591.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013592 |  | PASS | step 1: test_data/TD-TC-013592.step1.return.json; step 2: test_data/TD-TC-013592.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013593 |  | PASS | test_data/TD-TC-013593.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013550 |  | PASS | test_data/TD-TC-013550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013551 |  | PASS | test_data/TD-TC-013551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013552 |  | PASS | test_data/TD-TC-013552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013553 |  | PASS | step 1: test_data/TD-TC-013553.step1.return.json; step 2: test_data/TD-TC-013553.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013554 |  | PASS | step 1: test_data/TD-TC-013554.step1.return.json; step 2: test_data/TD-TC-013554.step2.void-return.json; step 3: test_data/TD-TC-013554.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013555 |  | PASS | step 1: test_data/TD-TC-013555.step1.return.json; step 2: test_data/TD-TC-013555.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013556 |  | PASS | test_data/TD-TC-013556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-013630 |  | PASS | test_data/TD-TC-013630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013558 |  | PASS | test_data/TD-TC-013558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013559 |  | PASS | test_data/TD-TC-013559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013560 |  | PASS | test_data/TD-TC-013560.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013561 |  | PASS | step 1: test_data/TD-TC-013561.step1.return.json; step 2: test_data/TD-TC-013561.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013562 |  | PASS | step 1: test_data/TD-TC-013562.step1.return.json; step 2: test_data/TD-TC-013562.step2.void-return.json; step 3: test_data/TD-TC-013562.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013563 |  | PASS | step 1: test_data/TD-TC-013563.step1.return.json; step 2: test_data/TD-TC-013563.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013564 |  | PASS | test_data/TD-TC-013564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013631 |  | PASS | test_data/TD-TC-013631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013580 |  | PASS | test_data/TD-TC-013580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013581 |  | PASS | test_data/TD-TC-013581.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013582 |  | PASS | test_data/TD-TC-013582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013583 |  | PASS | step 1: test_data/TD-TC-013583.step1.return.json; step 2: test_data/TD-TC-013583.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013584 |  | PASS | step 1: test_data/TD-TC-013584.step1.return.json; step 2: test_data/TD-TC-013584.step2.void-return.json; step 3: test_data/TD-TC-013584.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013585 |  | PASS | step 1: test_data/TD-TC-013585.step1.return.json; step 2: test_data/TD-TC-013585.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-013586 |  | PASS | test_data/TD-TC-013586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013566 |  | PASS | test_data/TD-TC-013566.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013567 |  | PASS | test_data/TD-TC-013567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013568 |  | PASS | test_data/TD-TC-013568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013569 |  | PASS | step 1: test_data/TD-TC-013569.step1.return.json; step 2: test_data/TD-TC-013569.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013570 |  | PASS | step 1: test_data/TD-TC-013570.step1.return.json; step 2: test_data/TD-TC-013570.step2.void-return.json; step 3: test_data/TD-TC-013570.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-013571 |  | PASS | step 1: test_data/TD-TC-013571.step1.return.json; step 2: test_data/TD-TC-013571.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8B4D24D4 | BUYPASS ATL105 Maestro Direct Debit | TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-8B4D24D4 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Maestro Direct Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013496** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013496.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013497** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013497.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013498** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013498.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013499** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013499.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013500** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013500.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013500.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013500.step2.cancellation.json`
  - **TC-013501** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013501.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013501.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013501.step2.completion.json`
  - **TC-013502** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013502.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013502.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013502.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013502.step3.reversal.json`
  - **TC-013503** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013503.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013503.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013503.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013503.step3.timeout-reversal.json`
  - **TC-013504** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013504.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013504.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013504.step2.completion.json`
  - **TC-013505** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013505.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013505.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013505.step2.completion.json`
  - **TC-013506** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013506.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013506.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013506.step2.cancellation.json`
  - **TC-013507** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013507.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013507.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013507.step2.split-tender.json`
  - **TC-013508** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013508.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013508.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013508.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013508.step3.cancellation.json`
  - **TC-013509** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013509.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013509.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013509.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013509.step3.totals.json`
  - **TC-013510** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013510.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013510.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013510.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013510.step3.totals.json`
  - **TC-013511** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013511.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013511.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013511.step2.totals.json`
  - **TC-013512** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013512.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013512.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013512.step2.completion.json`
  - **TC-013513** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-013513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013532** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013532.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013533** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013533.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013534** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013534.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013535** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013535.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013536** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013536.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013536.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013536.step2.cancellation.json`
  - **TC-013537** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013537.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013537.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013537.step2.completion.json`
  - **TC-013538** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013538.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013538.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013538.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013538.step3.reversal.json`
  - **TC-013539** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013539.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013539.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013539.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013539.step3.timeout-reversal.json`
  - **TC-013540** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013540.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013540.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013540.step2.completion.json`
  - **TC-013541** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013541.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013541.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013541.step2.completion.json`
  - **TC-013542** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013542.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013542.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013542.step2.cancellation.json`
  - **TC-013543** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013543.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013543.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013543.step2.split-tender.json`
  - **TC-013544** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013544.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013544.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013544.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013544.step3.cancellation.json`
  - **TC-013545** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013545.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013545.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013545.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013545.step3.totals.json`
  - **TC-013546** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013546.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013546.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013546.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013546.step3.totals.json`
  - **TC-013547** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013547.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013547.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013547.step2.totals.json`
  - **TC-013548** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013548.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013548.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013548.step2.completion.json`
  - **TC-013549** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-013549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013549.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013436** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013436.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013437** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013437.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013438** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013438.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013439** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013439.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013440** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013440.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013440.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013440.step2.cancellation.json`
  - **TC-013441** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013441.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013441.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013441.step2.completion.json`
  - **TC-013442** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013442.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013442.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013442.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013442.step3.reversal.json`
  - **TC-013443** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013443.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013443.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013443.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013443.step3.timeout-reversal.json`
  - **TC-013444** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013444.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013444.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013444.step2.completion.json`
  - **TC-013445** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013445.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013445.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013445.step2.completion.json`
  - **TC-013446** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013446.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013446.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013446.step2.cancellation.json`
  - **TC-013447** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013447.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013447.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013447.step2.split-tender.json`
  - **TC-013448** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013448.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013448.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013448.step2.completion.json`
  - **TC-013449** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013449.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013449.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013449.step2.completion.json`
  - **TC-013450** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013450.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013450.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013450.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013450.step3.cancellation.json`
  - **TC-013451** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013451.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013451.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013451.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013451.step3.totals.json`
  - **TC-013452** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013452.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013452.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013452.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013452.step3.totals.json`
  - **TC-013453** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013453.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013453.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013453.step2.totals.json`
  - **TC-013454** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013454.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013455** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013455.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013455.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013455.step2.completion.json`
  - **TC-013636** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip — TC-013636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013636.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013457** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013457.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013458** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013458.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013459** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013459.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013460** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013460.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013461** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013461.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013461.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013461.step2.cancellation.json`
  - **TC-013462** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013462.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013462.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013462.step2.completion.json`
  - **TC-013463** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013463.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013463.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013463.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013463.step3.reversal.json`
  - **TC-013464** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013464.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013464.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013464.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013464.step3.timeout-reversal.json`
  - **TC-013465** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013465.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013465.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013465.step2.completion.json`
  - **TC-013466** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013466.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013466.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013466.step2.completion.json`
  - **TC-013467** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013467.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013467.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013467.step2.cancellation.json`
  - **TC-013468** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013468.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013468.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013468.step2.split-tender.json`
  - **TC-013469** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013469.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013469.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013469.step2.completion.json`
  - **TC-013470** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013470.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013470.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013470.step2.completion.json`
  - **TC-013471** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013471.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013471.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013471.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013471.step3.cancellation.json`
  - **TC-013472** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013472.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013472.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013472.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013472.step3.totals.json`
  - **TC-013473** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013473.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013473.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013473.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013473.step3.totals.json`
  - **TC-013474** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013474.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013474.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013474.step2.totals.json`
  - **TC-013475** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013475.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013476** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013476.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013476.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013476.step2.completion.json`
  - **TC-013626** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013626.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-013634** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip — TC-013634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013634.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013514** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013514.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013515** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013515.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013516** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013516.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013517** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013517.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013518** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013518.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013518.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013518.step2.cancellation.json`
  - **TC-013519** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013519.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013519.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013519.step2.completion.json`
  - **TC-013520** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013520.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013520.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013520.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013520.step3.reversal.json`
  - **TC-013521** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013521.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013521.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013521.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013521.step3.timeout-reversal.json`
  - **TC-013522** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013522.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013522.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013522.step2.completion.json`
  - **TC-013523** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013523.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013523.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013523.step2.completion.json`
  - **TC-013524** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013524.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013524.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013524.step2.cancellation.json`
  - **TC-013525** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013525.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013525.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013525.step2.split-tender.json`
  - **TC-013526** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013526.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013526.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013526.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013526.step3.cancellation.json`
  - **TC-013527** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013527.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013527.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013527.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013527.step3.totals.json`
  - **TC-013528** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013528.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013528.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013528.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013528.step3.totals.json`
  - **TC-013529** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013529.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013529.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013529.step2.totals.json`
  - **TC-013530** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013530.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013530.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013530.step2.completion.json`
  - **TC-013531** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback — TC-013531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013531.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013478** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013478.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013479** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013479.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013480** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013480.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013481** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013481.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013482** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013482.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013482.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013482.step2.cancellation.json`
  - **TC-013483** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013483.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013483.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013483.step2.completion.json`
  - **TC-013484** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013484.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013484.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013484.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013484.step3.reversal.json`
  - **TC-013485** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013485.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013485.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013485.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013485.step3.timeout-reversal.json`
  - **TC-013486** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013486.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013486.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013486.step2.completion.json`
  - **TC-013487** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013487.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013487.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013487.step2.completion.json`
  - **TC-013488** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013488.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013488.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013488.step2.cancellation.json`
  - **TC-013489** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013489.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013489.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013489.step2.split-tender.json`
  - **TC-013490** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013490.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013490.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013490.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013490.step3.cancellation.json`
  - **TC-013491** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013491.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013491.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013491.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013491.step3.totals.json`
  - **TC-013492** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013492.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013492.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013492.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013492.step3.totals.json`
  - **TC-013493** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013493.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013493.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013493.step2.totals.json`
  - **TC-013494** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe — TC-013494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013494.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013494.step2.completion.json`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013611** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-013611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013611.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013612** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-013612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013612.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013613** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-013613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013613.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013614** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-013614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013614.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-013614.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013614.step2.totals.json`
  - **TC-013615** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-013615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013615.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013621** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-013621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013622** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-013622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013622.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013623** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-013623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013623.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013624** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-013624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013624.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-013624.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013624.step2.totals.json`
  - **TC-013625** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-013625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013625.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013594** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013594.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013595** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013595.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013596** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013596.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013597** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013597.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-013597.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013597.step2.totals.json`
  - **TC-013598** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013598.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013629** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013629.json` — 4 segments, 31 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013632** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip — TC-013632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013632.json` — 4 segments, 32 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013600** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip — TC-013600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013600.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013601** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip — TC-013601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013601.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013602** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip — TC-013602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013602.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013603** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip — TC-013603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013603.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-013603.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013603.step2.totals.json`
  - **TC-013604** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip — TC-013604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013604.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013635** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip — TC-013635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013635.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013616** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback — TC-013616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013616.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013617** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback — TC-013617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013617.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013618** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback — TC-013618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013618.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013619** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback — TC-013619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013619.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-013619.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013619.step2.totals.json`
  - **TC-013620** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback — TC-013620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013620.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013606** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe — TC-013606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013606.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013607** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe — TC-013607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013607.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013608** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe — TC-013608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013608.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013609** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe — TC-013609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013609.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-013609.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013609.step2.totals.json`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013315** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013315.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013316** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013316.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013317** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013317.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013319** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013319.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013320** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013320.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013321** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013321.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013322** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013322.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013323** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013323.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013325** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013325.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013326** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013326.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013333** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013333.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013334** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013334.json` — 3 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013335** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013335.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013336** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013336.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013337** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013337.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013338** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013338.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013338.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013338.step2.reversal.json`
  - **TC-013339** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013339.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013339.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013339.step2.timeout-reversal.json`
  - **TC-013340** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013340.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013340.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013340.step2.void.json`
  - **TC-013341** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013341.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013341.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013341.step2.timeout-reversal.json`
  - **TC-013342** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013342.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013342.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013342.step2.split-tender.json`
  - **TC-013343** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013343.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013343.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013343.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013343.step3.timeout-reversal.json`
  - **TC-013344** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013344.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013344.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013344.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013344.step3.purchase.json`
  - **TC-013345** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013345.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013345.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013345.step2.timeout-reversal.json`
  - **TC-013346** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013346.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013346.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013346.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013346.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013346.step4.timeout-reversal.json`
  - **TC-013347** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013347.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013347.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013347.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013347.step3.totals.json`
  - **TC-013348** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013348.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013348.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013348.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013348.step3.totals.json`
  - **TC-013349** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013349.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013349.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013349.step2.totals.json`
  - **TC-013351** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013351.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013352** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013352.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013354** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013354.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013395** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013395.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013396** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013396.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013397** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013397.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013399** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013399.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013400** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013400.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013401** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013401.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013402** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013402.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013403** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013403.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013405** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013405.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013406** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013406.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013413** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013413.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013414** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013414.json` — 3 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013415** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013415.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013416** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013416.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013417** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013417.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013418** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013418.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013419** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013419.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013419.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013419.step2.reversal.json`
  - **TC-013420** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013420.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013420.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013420.step2.timeout-reversal.json`
  - **TC-013421** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013421.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013421.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013421.step2.void.json`
  - **TC-013422** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013422.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013422.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013422.step2.timeout-reversal.json`
  - **TC-013423** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013423.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013423.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013423.step2.split-tender.json`
  - **TC-013424** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013424.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013424.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013424.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013424.step3.timeout-reversal.json`
  - **TC-013425** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013425.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013425.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013425.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013425.step3.purchase.json`
  - **TC-013426** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013426.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013426.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013426.step2.timeout-reversal.json`
  - **TC-013427** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013427.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013427.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013427.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013427.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013427.step4.timeout-reversal.json`
  - **TC-013428** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013428.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013428.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013428.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013428.step3.totals.json`
  - **TC-013429** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013429.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013429.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013429.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013429.step3.totals.json`
  - **TC-013430** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013430.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013430.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013430.step2.totals.json`
  - **TC-013432** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013432.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013433** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013433.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013435** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013435.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013186** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013186.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013187** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013187.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013188** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013188.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013189** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013189.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013190** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013190.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013191** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013191.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013192** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013192.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013193** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013193.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013194** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013194.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013195** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013195.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013196** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013196.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013197** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013197.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013198** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013198.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013199** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013199.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013200** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013200.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013201** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013201.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013202** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013202.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013203** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013203.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013204** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013204.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013205** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013205.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013206** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013206.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013207** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013207.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013208** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013208.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013209** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013209.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013210** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013210.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013211.json` — 4 segments, 42 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013212** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013212.json` — 4 segments, 39 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013213** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013213.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013214** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013214.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013214.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013214.step2.reversal.json`
  - **TC-013215** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013215.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013215.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013215.step2.timeout-reversal.json`
  - **TC-013216** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013216.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013216.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013216.step2.void.json`
  - **TC-013217** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013217.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013217.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013217.step2.timeout-reversal.json`
  - **TC-013218** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013218.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013218.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013218.step2.split-tender.json`
  - **TC-013219** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013219.step1.purchase.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013219.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013219.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013219.step3.timeout-reversal.json`
  - **TC-013220** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013220.step1.purchase.json` — 4 segments, 105 elements (33 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013220.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013220.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013220.step3.purchase.json`
  - **TC-013221** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013221.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013221.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013221.step2.timeout-reversal.json`
  - **TC-013222** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013222.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013222.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013222.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013222.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013222.step4.timeout-reversal.json`
  - **TC-013223** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013223.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013223.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013223.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013223.step3.totals.json`
  - **TC-013224** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013224.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013224.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013224.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013224.step3.totals.json`
  - **TC-013225** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013225.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013225.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013225.step2.totals.json`
  - **TC-013226** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013226.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013228** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013228.json` — 4 segments, 42 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013229** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013229.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013230** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013230.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013231** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013231.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013232** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013232.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013233** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013233.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013633** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip — TC-013633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013633.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013234** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013234.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013235** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013235.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013236** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013236.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013237** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013237.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013238** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013238.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013239** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013239.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013240** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013240.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013241** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013241.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013242** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013242.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013243** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013243.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013244** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013244.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013245** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013245.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013246** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013246.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013247** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013247.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013248** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013248.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013249** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013249.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013250** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013250.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013251** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013251.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013252** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013252.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013253** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013253.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013254** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013254.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013255** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013255.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013256** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013256.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013257** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013257.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013258** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013258.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013258.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013258.step2.reversal.json`
  - **TC-013259** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013259.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013259.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013259.step2.timeout-reversal.json`
  - **TC-013260** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013260.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013260.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013260.step2.void.json`
  - **TC-013261** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013261.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013261.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013261.step2.timeout-reversal.json`
  - **TC-013262** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013262.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013262.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013262.step2.split-tender.json`
  - **TC-013263** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013263.step1.purchase.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013263.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013263.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013263.step3.timeout-reversal.json`
  - **TC-013264** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013264.step1.purchase.json` — 4 segments, 105 elements (33 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013264.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013264.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013264.step3.purchase.json`
  - **TC-013265** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013265.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013265.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013265.step2.timeout-reversal.json`
  - **TC-013266** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013266.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013266.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013266.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013266.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013266.step4.timeout-reversal.json`
  - **TC-013267** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013267.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013267.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013267.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013267.step3.totals.json`
  - **TC-013268** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013268.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013268.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013268.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013268.step3.totals.json`
  - **TC-013269** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013269.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013269.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013269.step2.totals.json`
  - **TC-013270** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013270.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013272** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013272.json` — 4 segments, 42 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013273** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013273.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013274** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip — TC-013274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013274.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013355** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013355.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013356** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013356.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013357** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013357.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013359** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013359.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013360** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013360.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013361** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013361.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013362** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013362.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013363** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013363.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013365** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013365.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013366** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013366.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013373** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013373.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013374** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013374.json` — 3 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013375** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013375.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013376** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013376.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013377** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013378** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013378.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013378.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013378.step2.reversal.json`
  - **TC-013379** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013379.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013379.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013379.step2.timeout-reversal.json`
  - **TC-013380** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013380.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013380.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013380.step2.void.json`
  - **TC-013381** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013381.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013381.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013381.step2.timeout-reversal.json`
  - **TC-013382** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013382.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013382.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013382.step2.split-tender.json`
  - **TC-013383** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013383.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013383.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013383.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013383.step3.timeout-reversal.json`
  - **TC-013384** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013384.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013384.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013384.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013384.step3.purchase.json`
  - **TC-013385** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013385.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013385.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013385.step2.timeout-reversal.json`
  - **TC-013386** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013386.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013386.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013386.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013386.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013386.step4.timeout-reversal.json`
  - **TC-013387** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013387.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013387.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013387.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013387.step3.totals.json`
  - **TC-013388** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013388.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013388.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013388.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013388.step3.totals.json`
  - **TC-013389** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013389.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013389.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013389.step2.totals.json`
  - **TC-013391** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013391.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013392** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013392.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013394** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback — TC-013394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013394.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013275** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013275.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013276** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013276.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013277** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013277.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013279** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013279.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013280** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013280.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013281** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013281.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013282** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013282.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013283** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013283.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013285** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013285.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013286** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013286.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013293** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013293.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013294** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013294.json` — 3 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013295** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013295.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013296** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013296.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013297** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013297.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013298** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013298.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013298.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013298.step2.reversal.json`
  - **TC-013299** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013299.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013299.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013299.step2.timeout-reversal.json`
  - **TC-013300** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013300.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013300.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013300.step2.void.json`
  - **TC-013301** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013301.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013301.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013301.step2.timeout-reversal.json`
  - **TC-013302** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013302.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013302.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013302.step2.split-tender.json`
  - **TC-013303** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013303.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013303.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013303.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013303.step3.timeout-reversal.json`
  - **TC-013304** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013304.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013304.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013304.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013304.step3.purchase.json`
  - **TC-013305** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013305.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013305.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013305.step2.timeout-reversal.json`
  - **TC-013306** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013306.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013306.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013306.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013306.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013306.step4.timeout-reversal.json`
  - **TC-013307** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013307.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013307.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013307.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013307.step3.totals.json`
  - **TC-013308** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013308.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013308.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013308.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013308.step3.totals.json`
  - **TC-013309** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013309.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013309.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013309.step2.totals.json`
  - **TC-013312** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013312.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013314** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013314.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013627** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe — TC-013627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013627.json` — 3 segments, 20 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 141` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013573** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013573.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013574** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013574.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013575** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013575.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013576** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013576.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013576.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013576.step2.void-return.json`
  - **TC-013577** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013577.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013577.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013577.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013577.step3.totals.json`
  - **TC-013578** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013578.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013578.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013578.step2.totals.json`
  - **TC-013579** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-013579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013579.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013587** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013587.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013588** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013588.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013589** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013589.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013590** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013590.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013590.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013590.step2.void-return.json`
  - **TC-013591** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013591.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013591.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013591.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013591.step3.totals.json`
  - **TC-013592** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013592.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013592.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013592.step2.totals.json`
  - **TC-013593** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-013593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013593.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013550** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013550.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013551** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013551.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013552** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013552.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013553** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013553.step1.return.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013553.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013553.step2.void-return.json`
  - **TC-013554** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013554.step1.return.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013554.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013554.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013554.step3.totals.json`
  - **TC-013555** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013555.step1.return.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013555.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013555.step2.totals.json`
  - **TC-013556** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013556.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013630** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip — TC-013630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013630.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013558** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013558.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013559** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013559.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013560** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013560.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013561** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013561.step1.return.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013561.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013561.step2.void-return.json`
  - **TC-013562** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013562.step1.return.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013562.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013562.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013562.step3.totals.json`
  - **TC-013563** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013563.step1.return.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013563.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013563.step2.totals.json`
  - **TC-013564** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013564.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013631** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip — TC-013631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013631.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013580** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013580.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013581** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013581.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013582** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013582.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013583** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013583.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013583.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013583.step2.void-return.json`
  - **TC-013584** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013584.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013584.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013584.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013584.step3.totals.json`
  - **TC-013585** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013585.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013585.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013585.step2.totals.json`
  - **TC-013586** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback — TC-013586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013586.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013566** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe — TC-013566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013566.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013567** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe — TC-013567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013567.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013568** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe — TC-013568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013568.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013569** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe — TC-013569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013569.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013569.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013569.step2.void-return.json`
  - **TC-013570** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe — TC-013570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013570.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013570.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013570.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013570.step3.totals.json`
  - **TC-013571** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe — TC-013571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013571.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013571.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013571.step2.totals.json`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-MAESTRO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Maestro Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
