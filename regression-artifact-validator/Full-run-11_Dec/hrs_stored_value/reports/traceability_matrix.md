# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-a56f01b76b` · Filter `full-atl105` · Selection `{"network": ["HRS"], "platform": ["BUYPASS"], "program": ["STORED_VALUE"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:30:02.797033+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:30:05.300387+00:00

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
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016415 |  | PASS | test_data/TD-TC-016415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016417 |  | PASS | test_data/TD-TC-016417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016418 |  | PASS | test_data/TD-TC-016418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016419 |  | PASS | test_data/TD-TC-016419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016421 |  | PASS | test_data/TD-TC-016421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016422 |  | PASS | test_data/TD-TC-016422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016426 |  | PASS | test_data/TD-TC-016426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016427 |  | PASS | test_data/TD-TC-016427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016428 |  | PASS | test_data/TD-TC-016428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016429 |  | PASS | step 1: test_data/TD-TC-016429.step1.auth-only.json; step 2: test_data/TD-TC-016429.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016430 |  | PASS | step 1: test_data/TD-TC-016430.step1.auth-only.json; step 2: test_data/TD-TC-016430.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016431 |  | PASS | step 1: test_data/TD-TC-016431.step1.auth-only.json; step 2: test_data/TD-TC-016431.step2.completion.json; step 3: test_data/TD-TC-016431.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016432 |  | PASS | step 1: test_data/TD-TC-016432.step1.auth-only.json; step 2: test_data/TD-TC-016432.step2.completion.json; step 3: test_data/TD-TC-016432.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016433 |  | PASS | step 1: test_data/TD-TC-016433.step1.auth-only.json; step 2: test_data/TD-TC-016433.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016434 |  | PASS | step 1: test_data/TD-TC-016434.step1.auth-only.json; step 2: test_data/TD-TC-016434.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016435 |  | PASS | step 1: test_data/TD-TC-016435.step1.auth-only.json; step 2: test_data/TD-TC-016435.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016436 |  | PASS | step 1: test_data/TD-TC-016436.step1.auth-only.json; step 2: test_data/TD-TC-016436.step2.cancellation.json; step 3: test_data/TD-TC-016436.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016437 |  | PASS | step 1: test_data/TD-TC-016437.step1.auth-only.json; step 2: test_data/TD-TC-016437.step2.cancellation.json; step 3: test_data/TD-TC-016437.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016438 |  | PASS | step 1: test_data/TD-TC-016438.step1.auth-only.json; step 2: test_data/TD-TC-016438.step2.completion.json; step 3: test_data/TD-TC-016438.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016439 |  | PASS | step 1: test_data/TD-TC-016439.step1.auth-only.json; step 2: test_data/TD-TC-016439.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016441 |  | PASS | step 1: test_data/TD-TC-016441.step1.auth-only.json; step 2: test_data/TD-TC-016441.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016442 |  | PASS | test_data/TD-TC-016442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016443 |  | PASS | test_data/TD-TC-016443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016445 |  | PASS | test_data/TD-TC-016445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016478 |  | PASS | test_data/TD-TC-016478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016480 |  | PASS | test_data/TD-TC-016480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016481 |  | PASS | test_data/TD-TC-016481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016482 |  | PASS | test_data/TD-TC-016482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016484 |  | PASS | test_data/TD-TC-016484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016485 |  | PASS | test_data/TD-TC-016485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016489 |  | PASS | test_data/TD-TC-016489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016490 |  | PASS | test_data/TD-TC-016490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016491 |  | PASS | test_data/TD-TC-016491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016492 |  | PASS | test_data/TD-TC-016492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016493 |  | PASS | step 1: test_data/TD-TC-016493.step1.auth-only.json; step 2: test_data/TD-TC-016493.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016494 |  | PASS | step 1: test_data/TD-TC-016494.step1.auth-only.json; step 2: test_data/TD-TC-016494.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016495 |  | PASS | step 1: test_data/TD-TC-016495.step1.auth-only.json; step 2: test_data/TD-TC-016495.step2.completion.json; step 3: test_data/TD-TC-016495.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016496 |  | PASS | step 1: test_data/TD-TC-016496.step1.auth-only.json; step 2: test_data/TD-TC-016496.step2.completion.json; step 3: test_data/TD-TC-016496.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016497 |  | PASS | step 1: test_data/TD-TC-016497.step1.auth-only.json; step 2: test_data/TD-TC-016497.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016498 |  | PASS | step 1: test_data/TD-TC-016498.step1.auth-only.json; step 2: test_data/TD-TC-016498.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016499 |  | PASS | step 1: test_data/TD-TC-016499.step1.auth-only.json; step 2: test_data/TD-TC-016499.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016500 |  | PASS | step 1: test_data/TD-TC-016500.step1.auth-only.json; step 2: test_data/TD-TC-016500.step2.cancellation.json; step 3: test_data/TD-TC-016500.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016501 |  | PASS | step 1: test_data/TD-TC-016501.step1.auth-only.json; step 2: test_data/TD-TC-016501.step2.cancellation.json; step 3: test_data/TD-TC-016501.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016502 |  | PASS | step 1: test_data/TD-TC-016502.step1.auth-only.json; step 2: test_data/TD-TC-016502.step2.completion.json; step 3: test_data/TD-TC-016502.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016503 |  | PASS | step 1: test_data/TD-TC-016503.step1.auth-only.json; step 2: test_data/TD-TC-016503.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016505 |  | PASS | step 1: test_data/TD-TC-016505.step1.auth-only.json; step 2: test_data/TD-TC-016505.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016506 |  | PASS | test_data/TD-TC-016506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016507 |  | PASS | test_data/TD-TC-016507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016509 |  | PASS | test_data/TD-TC-016509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016595 |  | PASS | test_data/TD-TC-016595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016378 |  | PASS | test_data/TD-TC-016378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016380 |  | PASS | test_data/TD-TC-016380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016381 |  | PASS | test_data/TD-TC-016381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016382 |  | PASS | test_data/TD-TC-016382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016384 |  | PASS | test_data/TD-TC-016384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016385 |  | PASS | test_data/TD-TC-016385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016389 |  | PASS | test_data/TD-TC-016389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016390 |  | PASS | test_data/TD-TC-016390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016391 |  | PASS | test_data/TD-TC-016391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016392 |  | PASS | test_data/TD-TC-016392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016393 |  | PASS | test_data/TD-TC-016393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016394 |  | PASS | test_data/TD-TC-016394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016395 |  | PASS | step 1: test_data/TD-TC-016395.step1.auth-only.json; step 2: test_data/TD-TC-016395.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016396 |  | PASS | step 1: test_data/TD-TC-016396.step1.auth-only.json; step 2: test_data/TD-TC-016396.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016397 |  | PASS | step 1: test_data/TD-TC-016397.step1.auth-only.json; step 2: test_data/TD-TC-016397.step2.completion.json; step 3: test_data/TD-TC-016397.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016398 |  | PASS | step 1: test_data/TD-TC-016398.step1.auth-only.json; step 2: test_data/TD-TC-016398.step2.completion.json; step 3: test_data/TD-TC-016398.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016399 |  | PASS | step 1: test_data/TD-TC-016399.step1.auth-only.json; step 2: test_data/TD-TC-016399.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016400 |  | PASS | step 1: test_data/TD-TC-016400.step1.auth-only.json; step 2: test_data/TD-TC-016400.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016401 |  | PASS | step 1: test_data/TD-TC-016401.step1.auth-only.json; step 2: test_data/TD-TC-016401.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016402 |  | PASS | step 1: test_data/TD-TC-016402.step1.auth-only.json; step 2: test_data/TD-TC-016402.step2.cancellation.json; step 3: test_data/TD-TC-016402.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016403 |  | PASS | step 1: test_data/TD-TC-016403.step1.auth-only.json; step 2: test_data/TD-TC-016403.step2.cancellation.json; step 3: test_data/TD-TC-016403.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016404 |  | PASS | step 1: test_data/TD-TC-016404.step1.auth-only.json; step 2: test_data/TD-TC-016404.step2.completion.json; step 3: test_data/TD-TC-016404.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016405 |  | PASS | step 1: test_data/TD-TC-016405.step1.auth-only.json; step 2: test_data/TD-TC-016405.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016407 |  | PASS | step 1: test_data/TD-TC-016407.step1.auth-only.json; step 2: test_data/TD-TC-016407.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016409 |  | PASS | test_data/TD-TC-016409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016411 |  | PASS | test_data/TD-TC-016411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016412 |  | PASS | test_data/TD-TC-016412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016413 |  | PASS | test_data/TD-TC-016413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016414 |  | PASS | test_data/TD-TC-016414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016446 |  | PASS | test_data/TD-TC-016446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016448 |  | PASS | test_data/TD-TC-016448.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016449 |  | PASS | test_data/TD-TC-016449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016450 |  | PASS | test_data/TD-TC-016450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016452 |  | PASS | test_data/TD-TC-016452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016453 |  | PASS | test_data/TD-TC-016453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016457 |  | PASS | test_data/TD-TC-016457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016458 |  | PASS | test_data/TD-TC-016458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016459 |  | PASS | test_data/TD-TC-016459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016460 |  | PASS | test_data/TD-TC-016460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016461 |  | PASS | step 1: test_data/TD-TC-016461.step1.auth-only.json; step 2: test_data/TD-TC-016461.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016462 |  | PASS | step 1: test_data/TD-TC-016462.step1.auth-only.json; step 2: test_data/TD-TC-016462.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016463 |  | PASS | step 1: test_data/TD-TC-016463.step1.auth-only.json; step 2: test_data/TD-TC-016463.step2.completion.json; step 3: test_data/TD-TC-016463.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016464 |  | PASS | step 1: test_data/TD-TC-016464.step1.auth-only.json; step 2: test_data/TD-TC-016464.step2.completion.json; step 3: test_data/TD-TC-016464.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016465 |  | PASS | step 1: test_data/TD-TC-016465.step1.auth-only.json; step 2: test_data/TD-TC-016465.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016466 |  | PASS | step 1: test_data/TD-TC-016466.step1.auth-only.json; step 2: test_data/TD-TC-016466.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016467 |  | PASS | step 1: test_data/TD-TC-016467.step1.auth-only.json; step 2: test_data/TD-TC-016467.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016468 |  | PASS | step 1: test_data/TD-TC-016468.step1.auth-only.json; step 2: test_data/TD-TC-016468.step2.cancellation.json; step 3: test_data/TD-TC-016468.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016469 |  | PASS | step 1: test_data/TD-TC-016469.step1.auth-only.json; step 2: test_data/TD-TC-016469.step2.cancellation.json; step 3: test_data/TD-TC-016469.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016470 |  | PASS | step 1: test_data/TD-TC-016470.step1.auth-only.json; step 2: test_data/TD-TC-016470.step2.completion.json; step 3: test_data/TD-TC-016470.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016471 |  | PASS | step 1: test_data/TD-TC-016471.step1.auth-only.json; step 2: test_data/TD-TC-016471.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016473 |  | PASS | step 1: test_data/TD-TC-016473.step1.auth-only.json; step 2: test_data/TD-TC-016473.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016474 |  | PASS | test_data/TD-TC-016474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016475 |  | PASS | test_data/TD-TC-016475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL | business_scenario | request | TC-016477 |  | PASS | test_data/TD-TC-016477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016526 |  | PASS | test_data/TD-TC-016526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016527 |  | PASS | step 1: test_data/TD-TC-016527.step1.balance-inquiry.json; step 2: test_data/TD-TC-016527.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016528 |  | PASS | test_data/TD-TC-016528.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016532 |  | PASS | test_data/TD-TC-016532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016533 |  | PASS | step 1: test_data/TD-TC-016533.step1.balance-inquiry.json; step 2: test_data/TD-TC-016533.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016534 |  | PASS | test_data/TD-TC-016534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016523 |  | PASS | test_data/TD-TC-016523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016524 |  | PASS | step 1: test_data/TD-TC-016524.step1.balance-inquiry.json; step 2: test_data/TD-TC-016524.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016529 |  | PASS | test_data/TD-TC-016529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016530 |  | PASS | step 1: test_data/TD-TC-016530.step1.balance-inquiry.json; step 2: test_data/TD-TC-016530.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016531 |  | PASS | test_data/TD-TC-016531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016344 |  | PASS | test_data/TD-TC-016344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016345 |  | PASS | test_data/TD-TC-016345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016346 |  | PASS | step 1: test_data/TD-TC-016346.step1.purchase.json; step 2: test_data/TD-TC-016346.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016347 |  | PASS | step 1: test_data/TD-TC-016347.step1.purchase.json; step 2: test_data/TD-TC-016347.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016348 |  | PASS | step 1: test_data/TD-TC-016348.step1.purchase.json; step 2: test_data/TD-TC-016348.step2.timeout-reversal.json; step 3: test_data/TD-TC-016348.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016349 |  | PASS | step 1: test_data/TD-TC-016349.step1.purchase.json; step 2: test_data/TD-TC-016349.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016350 |  | PASS | step 1: test_data/TD-TC-016350.step1.purchase.json; step 2: test_data/TD-TC-016350.step2.timeout-reversal.json; step 3: test_data/TD-TC-016350.step3.timeout-reversal.json; step 4: test_data/TD-TC-016350.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016351 |  | PASS | step 1: test_data/TD-TC-016351.step1.purchase.json; step 2: test_data/TD-TC-016351.step2.reversal.json; step 3: test_data/TD-TC-016351.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016352 |  | PASS | step 1: test_data/TD-TC-016352.step1.purchase.json; step 2: test_data/TD-TC-016352.step2.timeout-reversal.json; step 3: test_data/TD-TC-016352.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016353 |  | PASS | step 1: test_data/TD-TC-016353.step1.purchase.json; step 2: test_data/TD-TC-016353.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016355 |  | PASS | test_data/TD-TC-016355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016367 |  | PASS | test_data/TD-TC-016367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016368 |  | PASS | test_data/TD-TC-016368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016369 |  | PASS | step 1: test_data/TD-TC-016369.step1.purchase.json; step 2: test_data/TD-TC-016369.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016370 |  | PASS | step 1: test_data/TD-TC-016370.step1.purchase.json; step 2: test_data/TD-TC-016370.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016371 |  | PASS | step 1: test_data/TD-TC-016371.step1.purchase.json; step 2: test_data/TD-TC-016371.step2.timeout-reversal.json; step 3: test_data/TD-TC-016371.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016372 |  | PASS | step 1: test_data/TD-TC-016372.step1.purchase.json; step 2: test_data/TD-TC-016372.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016373 |  | PASS | step 1: test_data/TD-TC-016373.step1.purchase.json; step 2: test_data/TD-TC-016373.step2.timeout-reversal.json; step 3: test_data/TD-TC-016373.step3.timeout-reversal.json; step 4: test_data/TD-TC-016373.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016374 |  | PASS | step 1: test_data/TD-TC-016374.step1.purchase.json; step 2: test_data/TD-TC-016374.step2.reversal.json; step 3: test_data/TD-TC-016374.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016375 |  | PASS | step 1: test_data/TD-TC-016375.step1.purchase.json; step 2: test_data/TD-TC-016375.step2.timeout-reversal.json; step 3: test_data/TD-TC-016375.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016376 |  | PASS | step 1: test_data/TD-TC-016376.step1.purchase.json; step 2: test_data/TD-TC-016376.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016377 |  | PASS | test_data/TD-TC-016377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016333 |  | PASS | test_data/TD-TC-016333.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016334 |  | PASS | test_data/TD-TC-016334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016335 |  | PASS | step 1: test_data/TD-TC-016335.step1.purchase.json; step 2: test_data/TD-TC-016335.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016336 |  | PASS | step 1: test_data/TD-TC-016336.step1.purchase.json; step 2: test_data/TD-TC-016336.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016337 |  | PASS | step 1: test_data/TD-TC-016337.step1.purchase.json; step 2: test_data/TD-TC-016337.step2.timeout-reversal.json; step 3: test_data/TD-TC-016337.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016338 |  | PASS | step 1: test_data/TD-TC-016338.step1.purchase.json; step 2: test_data/TD-TC-016338.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016339 |  | PASS | step 1: test_data/TD-TC-016339.step1.purchase.json; step 2: test_data/TD-TC-016339.step2.timeout-reversal.json; step 3: test_data/TD-TC-016339.step3.timeout-reversal.json; step 4: test_data/TD-TC-016339.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016340 |  | PASS | step 1: test_data/TD-TC-016340.step1.purchase.json; step 2: test_data/TD-TC-016340.step2.reversal.json; step 3: test_data/TD-TC-016340.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016341 |  | PASS | step 1: test_data/TD-TC-016341.step1.purchase.json; step 2: test_data/TD-TC-016341.step2.timeout-reversal.json; step 3: test_data/TD-TC-016341.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016342 |  | PASS | step 1: test_data/TD-TC-016342.step1.purchase.json; step 2: test_data/TD-TC-016342.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016356 |  | PASS | test_data/TD-TC-016356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016357 |  | PASS | test_data/TD-TC-016357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016358 |  | PASS | step 1: test_data/TD-TC-016358.step1.purchase.json; step 2: test_data/TD-TC-016358.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016359 |  | PASS | step 1: test_data/TD-TC-016359.step1.purchase.json; step 2: test_data/TD-TC-016359.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016360 |  | PASS | step 1: test_data/TD-TC-016360.step1.purchase.json; step 2: test_data/TD-TC-016360.step2.timeout-reversal.json; step 3: test_data/TD-TC-016360.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016361 |  | PASS | step 1: test_data/TD-TC-016361.step1.purchase.json; step 2: test_data/TD-TC-016361.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016362 |  | PASS | step 1: test_data/TD-TC-016362.step1.purchase.json; step 2: test_data/TD-TC-016362.step2.timeout-reversal.json; step 3: test_data/TD-TC-016362.step3.timeout-reversal.json; step 4: test_data/TD-TC-016362.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016363 |  | PASS | step 1: test_data/TD-TC-016363.step1.purchase.json; step 2: test_data/TD-TC-016363.step2.reversal.json; step 3: test_data/TD-TC-016363.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016364 |  | PASS | step 1: test_data/TD-TC-016364.step1.purchase.json; step 2: test_data/TD-TC-016364.step2.timeout-reversal.json; step 3: test_data/TD-TC-016364.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016365 |  | PASS | step 1: test_data/TD-TC-016365.step1.purchase.json; step 2: test_data/TD-TC-016365.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL | business_scenario | request | TC-016366 |  | PASS | test_data/TD-TC-016366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016514 |  | PASS | test_data/TD-TC-016514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016515 |  | PASS | step 1: test_data/TD-TC-016515.step1.return.json; step 2: test_data/TD-TC-016515.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016516 |  | PASS | test_data/TD-TC-016516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016520 |  | PASS | test_data/TD-TC-016520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016521 |  | PASS | step 1: test_data/TD-TC-016521.step1.return.json; step 2: test_data/TD-TC-016521.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016522 |  | PASS | test_data/TD-TC-016522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE | business_scenario | request | TC-016510 |  | PASS | test_data/TD-TC-016510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE | business_scenario | request | TC-016511 |  | PASS | step 1: test_data/TD-TC-016511.step1.return.json; step 2: test_data/TD-TC-016511.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE | business_scenario | request | TC-016513 |  | PASS | step 1: test_data/TD-TC-016513.step1.return.json; step 2: test_data/TD-TC-016513.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL | business_scenario | request | TC-016517 |  | PASS | test_data/TD-TC-016517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL | business_scenario | request | TC-016518 |  | PASS | step 1: test_data/TD-TC-016518.step1.return.json; step 2: test_data/TD-TC-016518.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL | business_scenario | request | TC-016519 |  | PASS | test_data/TD-TC-016519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016538 |  | PASS | test_data/TD-TC-016538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016539 |  | PASS | step 1: test_data/TD-TC-016539.step1.sv-activation.json; step 2: test_data/TD-TC-016539.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016540 |  | PASS | test_data/TD-TC-016540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-016544 |  | PASS | test_data/TD-TC-016544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-016545 |  | PASS | step 1: test_data/TD-TC-016545.step1.sv-activation.json; step 2: test_data/TD-TC-016545.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-016546 |  | PASS | test_data/TD-TC-016546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-016535 |  | PASS | test_data/TD-TC-016535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-016536 |  | PASS | step 1: test_data/TD-TC-016536.step1.sv-activation.json; step 2: test_data/TD-TC-016536.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL | business_scenario | request | TC-016541 |  | PASS | test_data/TD-TC-016541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL | business_scenario | request | TC-016542 |  | PASS | step 1: test_data/TD-TC-016542.step1.sv-activation.json; step 2: test_data/TD-TC-016542.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL | business_scenario | request | TC-016543 |  | PASS | test_data/TD-TC-016543.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016562 |  | PASS | test_data/TD-TC-016562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016563 |  | PASS | step 1: test_data/TD-TC-016563.step1.sv-balance-merge.json; step 2: test_data/TD-TC-016563.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016564 |  | PASS | test_data/TD-TC-016564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-016568 |  | PASS | test_data/TD-TC-016568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-016569 |  | PASS | step 1: test_data/TD-TC-016569.step1.sv-balance-merge.json; step 2: test_data/TD-TC-016569.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-016570 |  | PASS | test_data/TD-TC-016570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-016559 |  | PASS | test_data/TD-TC-016559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-016560 |  | PASS | step 1: test_data/TD-TC-016560.step1.sv-balance-merge.json; step 2: test_data/TD-TC-016560.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-016565 |  | PASS | test_data/TD-TC-016565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-016566 |  | PASS | step 1: test_data/TD-TC-016566.step1.sv-balance-merge.json; step 2: test_data/TD-TC-016566.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-016567 |  | PASS | test_data/TD-TC-016567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016550 |  | PASS | test_data/TD-TC-016550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016551 |  | PASS | step 1: test_data/TD-TC-016551.step1.sv-deactivation.json; step 2: test_data/TD-TC-016551.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016552 |  | PASS | test_data/TD-TC-016552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-016556 |  | PASS | test_data/TD-TC-016556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-016557 |  | PASS | step 1: test_data/TD-TC-016557.step1.sv-deactivation.json; step 2: test_data/TD-TC-016557.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-016558 |  | PASS | test_data/TD-TC-016558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-016547 |  | PASS | test_data/TD-TC-016547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-016548 |  | PASS | step 1: test_data/TD-TC-016548.step1.sv-deactivation.json; step 2: test_data/TD-TC-016548.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-016553 |  | PASS | test_data/TD-TC-016553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-016554 |  | PASS | step 1: test_data/TD-TC-016554.step1.sv-deactivation.json; step 2: test_data/TD-TC-016554.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-016555 |  | PASS | test_data/TD-TC-016555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016586 |  | PASS | test_data/TD-TC-016586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016587 |  | PASS | step 1: test_data/TD-TC-016587.step1.sv-recharge.json; step 2: test_data/TD-TC-016587.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016588 |  | PASS | test_data/TD-TC-016588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-016592 |  | PASS | test_data/TD-TC-016592.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-016593 |  | PASS | step 1: test_data/TD-TC-016593.step1.sv-recharge.json; step 2: test_data/TD-TC-016593.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-016594 |  | PASS | test_data/TD-TC-016594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-016583 |  | PASS | test_data/TD-TC-016583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-016584 |  | PASS | step 1: test_data/TD-TC-016584.step1.sv-recharge.json; step 2: test_data/TD-TC-016584.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-016598 |  | PASS | test_data/TD-TC-016598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL | business_scenario | request | TC-016589 |  | PASS | test_data/TD-TC-016589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL | business_scenario | request | TC-016590 |  | PASS | step 1: test_data/TD-TC-016590.step1.sv-recharge.json; step 2: test_data/TD-TC-016590.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL | business_scenario | request | TC-016591 |  | PASS | test_data/TD-TC-016591.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016574 |  | PASS | test_data/TD-TC-016574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016575 |  | PASS | step 1: test_data/TD-TC-016575.step1.sv-replace-card.json; step 2: test_data/TD-TC-016575.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016576 |  | PASS | test_data/TD-TC-016576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-016580 |  | PASS | test_data/TD-TC-016580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-016581 |  | PASS | step 1: test_data/TD-TC-016581.step1.sv-replace-card.json; step 2: test_data/TD-TC-016581.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-016582 |  | PASS | test_data/TD-TC-016582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-016571 |  | PASS | test_data/TD-TC-016571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-016572 |  | PASS | step 1: test_data/TD-TC-016572.step1.sv-replace-card.json; step 2: test_data/TD-TC-016572.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-016597 |  | PASS | test_data/TD-TC-016597.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-016577 |  | PASS | test_data/TD-TC-016577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-016578 |  | PASS | step 1: test_data/TD-TC-016578.step1.sv-replace-card.json; step 2: test_data/TD-TC-016578.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-016579 |  | PASS | test_data/TD-TC-016579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-016596 |  | PASS | test_data/TD-TC-016596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2A0EDDD9 | BUYPASS ATL105 HRS Stored Value | TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-2A0EDDD9 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 HRS Stored Value
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016415** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016415.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016417** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016417.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016418** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016418.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016419** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016419.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016421** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016421.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016422** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016422.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016426** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016426.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016427** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016427.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016428** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016428.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016429** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016429.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016429.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016429.step2.cancellation.json`
  - **TC-016430** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016430.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016430.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016430.step2.completion.json`
  - **TC-016431** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016431.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016431.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016431.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016431.step3.reversal.json`
  - **TC-016432** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016432.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016432.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016432.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016432.step3.timeout-reversal.json`
  - **TC-016433** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016433.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016433.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016433.step2.completion.json`
  - **TC-016434** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016434.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016434.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016434.step2.completion.json`
  - **TC-016435** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016435.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016435.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016435.step2.split-tender.json`
  - **TC-016436** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016436.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016436.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016436.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016436.step3.cancellation.json`
  - **TC-016437** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016437.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016437.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016437.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016437.step3.totals.json`
  - **TC-016438** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016438.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016438.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016438.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016438.step3.totals.json`
  - **TC-016439** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016439.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016439.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016439.step2.totals.json`
  - **TC-016441** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016441.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016441.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016441.step2.completion.json`
  - **TC-016442** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016442.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016443** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016443.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016445** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe — TC-016445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016445.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016478** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016478.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016480** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016480.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016481** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016481.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016482** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016482.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016484** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016484.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016485** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016485.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016489** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016489.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016490** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016490.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016491** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016491.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016492** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016492.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016493** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016493.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016493.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016493.step2.cancellation.json`
  - **TC-016494** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016494.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016494.step2.completion.json`
  - **TC-016495** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016495.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016495.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016495.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016495.step3.reversal.json`
  - **TC-016496** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016496.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016496.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016496.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016496.step3.timeout-reversal.json`
  - **TC-016497** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016497.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016497.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016497.step2.completion.json`
  - **TC-016498** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016498.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016498.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016498.step2.completion.json`
  - **TC-016499** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016499.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016499.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016499.step2.split-tender.json`
  - **TC-016500** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016500.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016500.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016500.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016500.step3.cancellation.json`
  - **TC-016501** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016501.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016501.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016501.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016501.step3.totals.json`
  - **TC-016502** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016502.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016502.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016502.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016502.step3.totals.json`
  - **TC-016503** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016503.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016503.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016503.step2.totals.json`
  - **TC-016505** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016505.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016505.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016505.step2.completion.json`
  - **TC-016506** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016507** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016507.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016509** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016509.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016595** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-016595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016595.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 128` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016378** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016378.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016380** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016380.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016381** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016381.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016382** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016382.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016384** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016384.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016385** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016385.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016389** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016389.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016390** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016390.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016391** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016391.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016392** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016392.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016393** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016393.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016394** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016394.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016395** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016395.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016395.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016395.step2.cancellation.json`
  - **TC-016396** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016396.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016396.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016396.step2.completion.json`
  - **TC-016397** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016397.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016397.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016397.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016397.step3.reversal.json`
  - **TC-016398** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016398.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016398.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016398.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016398.step3.timeout-reversal.json`
  - **TC-016399** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016399.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016399.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016399.step2.completion.json`
  - **TC-016400** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016400.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016400.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016400.step2.completion.json`
  - **TC-016401** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016401.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016401.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016401.step2.split-tender.json`
  - **TC-016402** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016402.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016402.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016402.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016402.step3.cancellation.json`
  - **TC-016403** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016403.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016403.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016403.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016403.step3.totals.json`
  - **TC-016404** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016404.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016404.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016404.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016404.step3.totals.json`
  - **TC-016405** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016405.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016405.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016405.step2.totals.json`
  - **TC-016407** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016407.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016407.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016407.step2.completion.json`
  - **TC-016409** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016409.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016411** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016411.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016412** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016412.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016413** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016413.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016414** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe — TC-016414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016414.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016446** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016446.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016448** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016448.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016449** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016449.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016450** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016450.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016452** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016452.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016453** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016453.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016457** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016457.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016458** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016458.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016459** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016459.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016460** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016460.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016461** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016461.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016461.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016461.step2.cancellation.json`
  - **TC-016462** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016462.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016462.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016462.step2.completion.json`
  - **TC-016463** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016463.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016463.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016463.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016463.step3.reversal.json`
  - **TC-016464** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016464.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016464.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016464.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016464.step3.timeout-reversal.json`
  - **TC-016465** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016465.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016465.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016465.step2.completion.json`
  - **TC-016466** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016466.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016466.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016466.step2.completion.json`
  - **TC-016467** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016467.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016467.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016467.step2.split-tender.json`
  - **TC-016468** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016468.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016468.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016468.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016468.step3.cancellation.json`
  - **TC-016469** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016469.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016469.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016469.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016469.step3.totals.json`
  - **TC-016470** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016470.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016470.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016470.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016470.step3.totals.json`
  - **TC-016471** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016471.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016471.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016471.step2.totals.json`
  - **TC-016473** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016473.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016473.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016473.step2.completion.json`
  - **TC-016474** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016474.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016475** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016475.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016477** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed — TC-016477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016477.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016526** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-016526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016526.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016527** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-016527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016527.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016527.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016527.step2.totals.json`
  - **TC-016528** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-016528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016528.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016532** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-016532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016532.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016533** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-016533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016533.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016533.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016533.step2.totals.json`
  - **TC-016534** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-016534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016534.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016523** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe — TC-016523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016523.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016524** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe — TC-016524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016524.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016524.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016524.step2.totals.json`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016529** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed — TC-016529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016529.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016530** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed — TC-016530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016530.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016530.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016530.step2.totals.json`
  - **TC-016531** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed — TC-016531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016531.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016344** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016344.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016345** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016345.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016346** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016346.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016346.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016346.step2.reversal.json`
  - **TC-016347** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016347.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016347.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016347.step2.timeout-reversal.json`
  - **TC-016348** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016348.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016348.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016348.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016348.step3.purchase.json`
  - **TC-016349** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016349.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016349.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016349.step2.timeout-reversal.json`
  - **TC-016350** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016350.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016350.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016350.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016350.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016350.step4.timeout-reversal.json`
  - **TC-016351** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016351.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016351.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016351.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016351.step3.totals.json`
  - **TC-016352** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016352.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016352.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016352.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016352.step3.totals.json`
  - **TC-016353** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016353.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016353.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016353.step2.totals.json`
  - **TC-016355** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-016355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016355.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016367** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016367.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016368** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016368.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016369** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016369.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016369.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016369.step2.reversal.json`
  - **TC-016370** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016370.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016370.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016370.step2.timeout-reversal.json`
  - **TC-016371** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016371.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016371.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016371.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016371.step3.purchase.json`
  - **TC-016372** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016372.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016372.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016372.step2.timeout-reversal.json`
  - **TC-016373** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016373.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016373.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016373.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016373.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016373.step4.timeout-reversal.json`
  - **TC-016374** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016374.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016374.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016374.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016374.step3.totals.json`
  - **TC-016375** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016375.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016375.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016375.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016375.step3.totals.json`
  - **TC-016376** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016376.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016376.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016376.step2.totals.json`
  - **TC-016377** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-016377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016333** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016333.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016334** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016334.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016335** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016335.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016335.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016335.step2.reversal.json`
  - **TC-016336** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016336.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016336.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016336.step2.timeout-reversal.json`
  - **TC-016337** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016337.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016337.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016337.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016337.step3.purchase.json`
  - **TC-016338** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016338.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016338.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016338.step2.timeout-reversal.json`
  - **TC-016339** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016339.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016339.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016339.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016339.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016339.step4.timeout-reversal.json`
  - **TC-016340** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016340.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016340.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016340.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016340.step3.totals.json`
  - **TC-016341** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016341.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016341.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016341.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016341.step3.totals.json`
  - **TC-016342** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe — TC-016342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016342.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016342.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016342.step2.totals.json`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016356** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016356.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016357** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016357.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016358** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016358.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016358.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016358.step2.reversal.json`
  - **TC-016359** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016359.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016359.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016359.step2.timeout-reversal.json`
  - **TC-016360** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016360.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016360.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016360.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016360.step3.purchase.json`
  - **TC-016361** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016361.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016361.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016361.step2.timeout-reversal.json`
  - **TC-016362** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016362.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016362.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016362.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016362.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016362.step4.timeout-reversal.json`
  - **TC-016363** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016363.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016363.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016363.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016363.step3.totals.json`
  - **TC-016364** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016364.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016364.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016364.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016364.step3.totals.json`
  - **TC-016365** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016365.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016365.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016365.step2.totals.json`
  - **TC-016366** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed — TC-016366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016366.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016514** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-016514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016514.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016515** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-016515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016515.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016515.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016515.step2.totals.json`
  - **TC-016516** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-016516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016516.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016520** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-016520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016520.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016521** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-016521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016521.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016521.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016521.step2.totals.json`
  - **TC-016522** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-016522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016522.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016510** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe — TC-016510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016510.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016511** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe — TC-016511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016511.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016511.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016511.step2.totals.json`
  - **TC-016513** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe — TC-016513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016513.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016513.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016513.step2.void-return.json`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016517** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed — TC-016517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016517.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016518** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed — TC-016518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016518.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016518.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016518.step2.totals.json`
  - **TC-016519** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed — TC-016519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016519.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016538** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe — TC-016538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016538.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016539** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe — TC-016539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016539.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-016539.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016539.step2.totals.json`
  - **TC-016540** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe — TC-016540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016540.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016544** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device — TC-016544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016544.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016545** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device — TC-016545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016545.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-016545.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016545.step2.totals.json`
  - **TC-016546** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device — TC-016546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016546.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016535** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe — TC-016535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016535.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016536** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe — TC-016536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016536.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-016536.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016536.step2.totals.json`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016541** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed — TC-016541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016541.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016542** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed — TC-016542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016542.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-016542.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016542.step2.totals.json`
  - **TC-016543** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed — TC-016543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016543.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016562** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe — TC-016562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016562.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016563** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe — TC-016563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016563.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-016563.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016563.step2.totals.json`
  - **TC-016564** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe — TC-016564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016564.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016568** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-016568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016568.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016569** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-016569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016569.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-016569.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016569.step2.totals.json`
  - **TC-016570** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-016570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016570.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016559** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe — TC-016559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016559.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016560** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe — TC-016560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016560.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-016560.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016560.step2.totals.json`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016565** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed — TC-016565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016565.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016566** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed — TC-016566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016566.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-016566.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016566.step2.totals.json`
  - **TC-016567** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed — TC-016567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016567.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016550** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe — TC-016550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016550.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016551** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe — TC-016551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016551.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-016551.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016551.step2.totals.json`
  - **TC-016552** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe — TC-016552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016552.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016556** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device — TC-016556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016556.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016557** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device — TC-016557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016557.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-016557.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016557.step2.totals.json`
  - **TC-016558** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device — TC-016558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016558.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016547** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe — TC-016547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016547.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016548** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe — TC-016548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016548.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-016548.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016548.step2.totals.json`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016553** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed — TC-016553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016553.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016554** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed — TC-016554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016554.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-016554.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016554.step2.totals.json`
  - **TC-016555** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed — TC-016555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016555.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016586** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe — TC-016586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016586.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016587** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe — TC-016587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016587.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-016587.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016587.step2.totals.json`
  - **TC-016588** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe — TC-016588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016588.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016592** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-016592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016592.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016593** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-016593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016593.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-016593.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016593.step2.totals.json`
  - **TC-016594** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-016594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016594.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016583** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe — TC-016583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016583.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016584** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe — TC-016584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016584.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-016584.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016584.step2.totals.json`
  - **TC-016598** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe — TC-016598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016598.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016589** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed — TC-016589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016589.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016590** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed — TC-016590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016590.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-016590.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016590.step2.totals.json`
  - **TC-016591** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed — TC-016591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016591.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016574** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe — TC-016574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016574.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016575** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe — TC-016575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016575.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-016575.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016575.step2.totals.json`
  - **TC-016576** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe — TC-016576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016576.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016580** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device — TC-016580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016580.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016581** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device — TC-016581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016581.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-016581.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016581.step2.totals.json`
  - **TC-016582** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device — TC-016582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016582.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016571** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe — TC-016571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016571.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016572** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe — TC-016572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016572.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-016572.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016572.step2.totals.json`
  - **TC-016597** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe — TC-016597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016597.json` — 3 segments, 21 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016577** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed — TC-016577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016577.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016578** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed — TC-016578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016578.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-016578.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016578.step2.totals.json`
  - **TC-016579** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed — TC-016579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016579.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016596** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed — TC-016596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016596.json` — 3 segments, 22 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 077` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@MCC_6051** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@MCC_6211** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-HRS-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HRS Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
