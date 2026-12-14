# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-abad1aef59` · Filter `full-atl105` · Selection `{"network": ["FLEETCOR2"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:30:28.365504+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:30:29.836109+00:00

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
| Total scenarios / test cases | 88 / 162 |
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
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006490 |  | PASS | test_data/TD-TC-006490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006491 |  | PASS | test_data/TD-TC-006491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006492 |  | PASS | test_data/TD-TC-006492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006493 |  | PASS | step 1: test_data/TD-TC-006493.step1.auth-only.json; step 2: test_data/TD-TC-006493.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006494 |  | PASS | step 1: test_data/TD-TC-006494.step1.auth-only.json; step 2: test_data/TD-TC-006494.step2.completion.json; step 3: test_data/TD-TC-006494.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006495 |  | PASS | step 1: test_data/TD-TC-006495.step1.auth-only.json; step 2: test_data/TD-TC-006495.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006496 |  | PASS | step 1: test_data/TD-TC-006496.step1.auth-only.json; step 2: test_data/TD-TC-006496.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006497 |  | PASS | step 1: test_data/TD-TC-006497.step1.auth-only.json; step 2: test_data/TD-TC-006497.step2.completion.json; step 3: test_data/TD-TC-006497.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006498 |  | PASS | step 1: test_data/TD-TC-006498.step1.auth-only.json; step 2: test_data/TD-TC-006498.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006499 |  | PASS | step 1: test_data/TD-TC-006499.step1.auth-only.json; step 2: test_data/TD-TC-006499.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006500 |  | PASS | test_data/TD-TC-006500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006549 |  | PASS | test_data/TD-TC-006549.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006513 |  | PASS | test_data/TD-TC-006513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006514 |  | PASS | test_data/TD-TC-006514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006515 |  | PASS | test_data/TD-TC-006515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006516 |  | PASS | step 1: test_data/TD-TC-006516.step1.auth-only.json; step 2: test_data/TD-TC-006516.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006517 |  | PASS | step 1: test_data/TD-TC-006517.step1.auth-only.json; step 2: test_data/TD-TC-006517.step2.completion.json; step 3: test_data/TD-TC-006517.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006518 |  | PASS | step 1: test_data/TD-TC-006518.step1.auth-only.json; step 2: test_data/TD-TC-006518.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006519 |  | PASS | step 1: test_data/TD-TC-006519.step1.auth-only.json; step 2: test_data/TD-TC-006519.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006520 |  | PASS | step 1: test_data/TD-TC-006520.step1.auth-only.json; step 2: test_data/TD-TC-006520.step2.completion.json; step 3: test_data/TD-TC-006520.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006521 |  | PASS | step 1: test_data/TD-TC-006521.step1.auth-only.json; step 2: test_data/TD-TC-006521.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006522 |  | PASS | step 1: test_data/TD-TC-006522.step1.auth-only.json; step 2: test_data/TD-TC-006522.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006523 |  | PASS | test_data/TD-TC-006523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006478 |  | PASS | test_data/TD-TC-006478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006479 |  | PASS | test_data/TD-TC-006479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006480 |  | PASS | test_data/TD-TC-006480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006481 |  | PASS | step 1: test_data/TD-TC-006481.step1.auth-only.json; step 2: test_data/TD-TC-006481.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006482 |  | PASS | step 1: test_data/TD-TC-006482.step1.auth-only.json; step 2: test_data/TD-TC-006482.step2.completion.json; step 3: test_data/TD-TC-006482.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006483 |  | PASS | step 1: test_data/TD-TC-006483.step1.auth-only.json; step 2: test_data/TD-TC-006483.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006484 |  | PASS | step 1: test_data/TD-TC-006484.step1.auth-only.json; step 2: test_data/TD-TC-006484.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006485 |  | PASS | step 1: test_data/TD-TC-006485.step1.auth-only.json; step 2: test_data/TD-TC-006485.step2.completion.json; step 3: test_data/TD-TC-006485.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006486 |  | PASS | step 1: test_data/TD-TC-006486.step1.auth-only.json; step 2: test_data/TD-TC-006486.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006488 |  | PASS | step 1: test_data/TD-TC-006488.step1.auth-only.json; step 2: test_data/TD-TC-006488.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-006552 |  | PASS | test_data/TD-TC-006552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006501 |  | PASS | test_data/TD-TC-006501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006502 |  | PASS | test_data/TD-TC-006502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006503 |  | PASS | test_data/TD-TC-006503.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006504 |  | PASS | step 1: test_data/TD-TC-006504.step1.auth-only.json; step 2: test_data/TD-TC-006504.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006505 |  | PASS | step 1: test_data/TD-TC-006505.step1.auth-only.json; step 2: test_data/TD-TC-006505.step2.completion.json; step 3: test_data/TD-TC-006505.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006506 |  | PASS | step 1: test_data/TD-TC-006506.step1.auth-only.json; step 2: test_data/TD-TC-006506.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006507 |  | PASS | step 1: test_data/TD-TC-006507.step1.auth-only.json; step 2: test_data/TD-TC-006507.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006508 |  | PASS | step 1: test_data/TD-TC-006508.step1.auth-only.json; step 2: test_data/TD-TC-006508.step2.completion.json; step 3: test_data/TD-TC-006508.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006509 |  | PASS | step 1: test_data/TD-TC-006509.step1.auth-only.json; step 2: test_data/TD-TC-006509.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006511 |  | PASS | step 1: test_data/TD-TC-006511.step1.auth-only.json; step 2: test_data/TD-TC-006511.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL | business_scenario | request | TC-006512 |  | PASS | test_data/TD-TC-006512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-006551 |  | PASS | test_data/TD-TC-006551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006382 |  | PASS | test_data/TD-TC-006382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006383 |  | PASS | test_data/TD-TC-006383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006385 |  | PASS | test_data/TD-TC-006385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006386 |  | PASS | test_data/TD-TC-006386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006387 |  | PASS | test_data/TD-TC-006387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006388 |  | PASS | test_data/TD-TC-006388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006390 |  | PASS | test_data/TD-TC-006390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006391 |  | PASS | test_data/TD-TC-006391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006396 |  | PASS | test_data/TD-TC-006396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006397 |  | PASS | test_data/TD-TC-006397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006398 |  | PASS | test_data/TD-TC-006398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006399 |  | PASS | test_data/TD-TC-006399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006402 |  | PASS | step 1: test_data/TD-TC-006402.step1.purchase.json; step 2: test_data/TD-TC-006402.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006403 |  | PASS | step 1: test_data/TD-TC-006403.step1.purchase.json; step 2: test_data/TD-TC-006403.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006404 |  | PASS | step 1: test_data/TD-TC-006404.step1.purchase.json; step 2: test_data/TD-TC-006404.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006405 |  | PASS | step 1: test_data/TD-TC-006405.step1.purchase.json; step 2: test_data/TD-TC-006405.step2.reversal.json; step 3: test_data/TD-TC-006405.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006406 |  | PASS | step 1: test_data/TD-TC-006406.step1.purchase.json; step 2: test_data/TD-TC-006406.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006409 |  | PASS | test_data/TD-TC-006409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006410 |  | PASS | test_data/TD-TC-006410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006412 |  | PASS | test_data/TD-TC-006412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006446 |  | PASS | test_data/TD-TC-006446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006447 |  | PASS | test_data/TD-TC-006447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006449 |  | PASS | test_data/TD-TC-006449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006450 |  | PASS | test_data/TD-TC-006450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006451 |  | PASS | test_data/TD-TC-006451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006452 |  | PASS | test_data/TD-TC-006452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006454 |  | PASS | test_data/TD-TC-006454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006455 |  | PASS | test_data/TD-TC-006455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006460 |  | PASS | test_data/TD-TC-006460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006461 |  | PASS | test_data/TD-TC-006461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006462 |  | PASS | test_data/TD-TC-006462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006463 |  | PASS | test_data/TD-TC-006463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006466 |  | PASS | test_data/TD-TC-006466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006467 |  | PASS | step 1: test_data/TD-TC-006467.step1.purchase.json; step 2: test_data/TD-TC-006467.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006468 |  | PASS | step 1: test_data/TD-TC-006468.step1.purchase.json; step 2: test_data/TD-TC-006468.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006469 |  | PASS | step 1: test_data/TD-TC-006469.step1.purchase.json; step 2: test_data/TD-TC-006469.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006470 |  | PASS | step 1: test_data/TD-TC-006470.step1.purchase.json; step 2: test_data/TD-TC-006470.step2.reversal.json; step 3: test_data/TD-TC-006470.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006471 |  | PASS | step 1: test_data/TD-TC-006471.step1.purchase.json; step 2: test_data/TD-TC-006471.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006474 |  | PASS | test_data/TD-TC-006474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006475 |  | PASS | test_data/TD-TC-006475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006477 |  | PASS | test_data/TD-TC-006477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006341 |  | PASS | test_data/TD-TC-006341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006342 |  | PASS | test_data/TD-TC-006342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006344 |  | PASS | test_data/TD-TC-006344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006345 |  | PASS | test_data/TD-TC-006345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006346 |  | PASS | test_data/TD-TC-006346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006347 |  | PASS | test_data/TD-TC-006347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006349 |  | PASS | test_data/TD-TC-006349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006350 |  | PASS | test_data/TD-TC-006350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006356 |  | PASS | test_data/TD-TC-006356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006357 |  | PASS | test_data/TD-TC-006357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006358 |  | PASS | test_data/TD-TC-006358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006359 |  | PASS | test_data/TD-TC-006359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006360 |  | PASS | test_data/TD-TC-006360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006363 |  | PASS | test_data/TD-TC-006363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006364 |  | PASS | test_data/TD-TC-006364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006365 |  | PASS | step 1: test_data/TD-TC-006365.step1.purchase.json; step 2: test_data/TD-TC-006365.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006366 |  | PASS | step 1: test_data/TD-TC-006366.step1.purchase.json; step 2: test_data/TD-TC-006366.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006367 |  | PASS | step 1: test_data/TD-TC-006367.step1.purchase.json; step 2: test_data/TD-TC-006367.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006368 |  | PASS | step 1: test_data/TD-TC-006368.step1.purchase.json; step 2: test_data/TD-TC-006368.step2.reversal.json; step 3: test_data/TD-TC-006368.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006369 |  | PASS | step 1: test_data/TD-TC-006369.step1.purchase.json; step 2: test_data/TD-TC-006369.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006373 |  | PASS | test_data/TD-TC-006373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006375 |  | PASS | test_data/TD-TC-006375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006376 |  | PASS | test_data/TD-TC-006376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006377 |  | PASS | test_data/TD-TC-006377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006378 |  | PASS | test_data/TD-TC-006378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006379 |  | PASS | test_data/TD-TC-006379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006380 |  | PASS | test_data/TD-TC-006380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006381 |  | PASS | test_data/TD-TC-006381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006413 |  | PASS | test_data/TD-TC-006413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006414 |  | PASS | test_data/TD-TC-006414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006416 |  | PASS | test_data/TD-TC-006416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006417 |  | PASS | test_data/TD-TC-006417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006418 |  | PASS | test_data/TD-TC-006418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006419 |  | PASS | test_data/TD-TC-006419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006421 |  | PASS | test_data/TD-TC-006421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006422 |  | PASS | test_data/TD-TC-006422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006428 |  | PASS | test_data/TD-TC-006428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006429 |  | PASS | test_data/TD-TC-006429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006430 |  | PASS | test_data/TD-TC-006430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006431 |  | PASS | test_data/TD-TC-006431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006434 |  | PASS | test_data/TD-TC-006434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006435 |  | PASS | step 1: test_data/TD-TC-006435.step1.purchase.json; step 2: test_data/TD-TC-006435.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006436 |  | PASS | step 1: test_data/TD-TC-006436.step1.purchase.json; step 2: test_data/TD-TC-006436.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006437 |  | PASS | step 1: test_data/TD-TC-006437.step1.purchase.json; step 2: test_data/TD-TC-006437.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006438 |  | PASS | step 1: test_data/TD-TC-006438.step1.purchase.json; step 2: test_data/TD-TC-006438.step2.reversal.json; step 3: test_data/TD-TC-006438.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006439 |  | PASS | step 1: test_data/TD-TC-006439.step1.purchase.json; step 2: test_data/TD-TC-006439.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006442 |  | PASS | test_data/TD-TC-006442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006443 |  | PASS | test_data/TD-TC-006443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL | business_scenario | request | TC-006445 |  | PASS | test_data/TD-TC-006445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006531 |  | PASS | test_data/TD-TC-006531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006532 |  | PASS | test_data/TD-TC-006532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006533 |  | PASS | step 1: test_data/TD-TC-006533.step1.return.json; step 2: test_data/TD-TC-006533.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006534 |  | PASS | step 1: test_data/TD-TC-006534.step1.return.json; step 2: test_data/TD-TC-006534.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006535 |  | PASS | step 1: test_data/TD-TC-006535.step1.return.json; step 2: test_data/TD-TC-006535.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006536 |  | PASS | test_data/TD-TC-006536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006543 |  | PASS | test_data/TD-TC-006543.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006544 |  | PASS | test_data/TD-TC-006544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006545 |  | PASS | step 1: test_data/TD-TC-006545.step1.return.json; step 2: test_data/TD-TC-006545.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006546 |  | PASS | step 1: test_data/TD-TC-006546.step1.return.json; step 2: test_data/TD-TC-006546.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006547 |  | PASS | step 1: test_data/TD-TC-006547.step1.return.json; step 2: test_data/TD-TC-006547.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006548 |  | PASS | test_data/TD-TC-006548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006524 |  | PASS | test_data/TD-TC-006524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006525 |  | PASS | test_data/TD-TC-006525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006526 |  | PASS | step 1: test_data/TD-TC-006526.step1.return.json; step 2: test_data/TD-TC-006526.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006527 |  | PASS | step 1: test_data/TD-TC-006527.step1.return.json; step 2: test_data/TD-TC-006527.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006528 |  | PASS | step 1: test_data/TD-TC-006528.step1.return.json; step 2: test_data/TD-TC-006528.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006530 |  | PASS | step 1: test_data/TD-TC-006530.step1.return.json; step 2: test_data/TD-TC-006530.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006550 |  | PASS | test_data/TD-TC-006550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE | business_scenario | request | TC-006553 |  | PASS | test_data/TD-TC-006553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL | business_scenario | request | TC-006537 |  | PASS | test_data/TD-TC-006537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL | business_scenario | request | TC-006538 |  | PASS | test_data/TD-TC-006538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL | business_scenario | request | TC-006539 |  | PASS | step 1: test_data/TD-TC-006539.step1.return.json; step 2: test_data/TD-TC-006539.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL | business_scenario | request | TC-006540 |  | PASS | step 1: test_data/TD-TC-006540.step1.return.json; step 2: test_data/TD-TC-006540.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL | business_scenario | request | TC-006541 |  | PASS | step 1: test_data/TD-TC-006541.step1.return.json; step 2: test_data/TD-TC-006541.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL | business_scenario | request | TC-006542 |  | PASS | test_data/TD-TC-006542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-DDB34791 | BUYPASS ATL105 Fleetcor2 Fleet | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-DDB34791 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Fleetcor2 Fleet
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006490** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006490.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006491** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006491.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006492** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006492.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006493** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006493.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006493.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006493.step2.completion.json`
  - **TC-006494** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006494.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006494.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006494.step3.reversal.json`
  - **TC-006495** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006495.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006495.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006495.step2.completion.json`
  - **TC-006496** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006496.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006496.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006496.step2.completion.json`
  - **TC-006497** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006497.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006497.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006497.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006497.step3.totals.json`
  - **TC-006498** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006498.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006498.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006498.step2.totals.json`
  - **TC-006499** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006499.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006499.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006499.step2.completion.json`
  - **TC-006500** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006500.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006549** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe — TC-006549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006549.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006513** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006513.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006514** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006514.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006515** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006515.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006516** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006516.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006516.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006516.step2.completion.json`
  - **TC-006517** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006517.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006517.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006517.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006517.step3.reversal.json`
  - **TC-006518** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006518.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006518.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006518.step2.completion.json`
  - **TC-006519** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006519.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006519.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006519.step2.completion.json`
  - **TC-006520** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006520.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006520.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006520.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006520.step3.totals.json`
  - **TC-006521** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006521.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006521.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006521.step2.totals.json`
  - **TC-006522** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006522.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006522.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006522.step2.completion.json`
  - **TC-006523** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006523.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006478** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006478.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006479** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006479.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006480** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006480.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006481** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006481.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006481.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006481.step2.completion.json`
  - **TC-006482** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006482.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006482.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006482.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006482.step3.reversal.json`
  - **TC-006483** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006483.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006483.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006483.step2.completion.json`
  - **TC-006484** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006484.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006484.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006484.step2.completion.json`
  - **TC-006485** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006485.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006485.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006485.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006485.step3.totals.json`
  - **TC-006486** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006486.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006486.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006486.step2.totals.json`
  - **TC-006488** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006488.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006488.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006488.step2.completion.json`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006552** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe — TC-006552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006552.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006501** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006501.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006502** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006502.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006503** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006503.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006504** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006504.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006504.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006504.step2.completion.json`
  - **TC-006505** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006505.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006505.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006505.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006505.step3.reversal.json`
  - **TC-006506** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006506.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006506.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006506.step2.completion.json`
  - **TC-006507** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006507.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006507.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006507.step2.completion.json`
  - **TC-006508** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006508.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006508.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006508.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006508.step3.totals.json`
  - **TC-006509** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006509.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006509.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006509.step2.totals.json`
  - **TC-006511** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006511.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006511.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006511.step2.completion.json`
  - **TC-006512** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006512.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006551** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed — TC-006551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006551.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006382** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006382.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006383** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006383.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006385** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006385.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006386** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006386.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006387** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006387.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006388** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006388.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006390** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006390.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006391** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006391.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006396** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006396.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006397** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006397.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006398** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006398.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006399** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006399.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006402** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006402.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006402.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006402.step2.reversal.json`
  - **TC-006403** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006403.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006403.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006403.step2.void.json`
  - **TC-006404** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006404.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006404.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006404.step2.split-tender.json`
  - **TC-006405** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006405.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006405.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006405.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006405.step3.totals.json`
  - **TC-006406** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006406.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006406.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006406.step2.totals.json`
  - **TC-006409** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006409.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006410** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006410.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006412** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006412.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006446** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006446.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006447** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006447.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006449** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006449.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006450** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006450.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006451** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006451.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006452** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006452.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006454** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006454.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006455** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006455.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006460** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006460.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006461** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006461.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006462** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006462.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006463** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006463.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006466** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006466.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006467** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006467.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006467.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006467.step2.reversal.json`
  - **TC-006468** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006468.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006468.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006468.step2.void.json`
  - **TC-006469** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006469.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006469.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006469.step2.split-tender.json`
  - **TC-006470** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006470.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006470.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006470.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006470.step3.totals.json`
  - **TC-006471** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006471.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006471.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006471.step2.totals.json`
  - **TC-006474** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006474.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006475** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006475.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006477** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006477.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006341** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006341.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006342** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006342.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006344** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006344.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006345** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006345.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006346** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006346.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006347** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006347.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006349** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006349.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006350** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006350.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006356** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006356.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006357** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006357.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006358** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006358.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006359** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006359.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006360** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006360.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006363** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006363.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006364** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006364.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006365** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006365.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006365.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006365.step2.reversal.json`
  - **TC-006366** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006366.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006366.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006366.step2.void.json`
  - **TC-006367** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006367.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006367.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006367.step2.split-tender.json`
  - **TC-006368** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006368.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006368.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006368.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006368.step3.totals.json`
  - **TC-006369** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006369.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006369.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006369.step2.totals.json`
  - **TC-006373** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006373.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006375** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006375.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006376** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006376.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006377** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006377.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006378** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006378.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006379** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006379.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006380** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006380.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006381** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe — TC-006381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006381.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006413** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006413.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006414** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006414.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006416** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006416.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006417** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006417.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006418** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006418.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006419** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006419.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006421** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006421.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006422** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006422.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006428** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006428.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006429** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006429.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006430** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006430.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006431** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006431.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006434** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006434.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006435** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006435.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006435.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006435.step2.reversal.json`
  - **TC-006436** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006436.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006436.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006436.step2.void.json`
  - **TC-006437** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006437.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006437.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006437.step2.split-tender.json`
  - **TC-006438** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006438.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006438.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006438.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006438.step3.totals.json`
  - **TC-006439** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006439.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006439.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006439.step2.totals.json`
  - **TC-006442** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006442.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006443** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006443.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006445** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed — TC-006445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006445.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006531** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006531.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006532** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006532.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006533** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006533.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006533.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006533.step2.reversal.json`
  - **TC-006534** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006534.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006534.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006534.step2.reversal.json`
  - **TC-006535** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006535.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006535.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006535.step2.totals.json`
  - **TC-006536** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006536.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006543** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006543.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006544** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006544.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006545** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006545.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006545.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006545.step2.reversal.json`
  - **TC-006546** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006546.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006546.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006546.step2.reversal.json`
  - **TC-006547** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006547.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006547.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006547.step2.totals.json`
  - **TC-006548** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006548.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006524** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006524.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006525** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006525.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006526** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006526.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006526.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006526.step2.reversal.json`
  - **TC-006527** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006527.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006527.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006527.step2.reversal.json`
  - **TC-006528** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006528.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006528.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006528.step2.totals.json`
  - **TC-006530** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006530.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006530.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006530.step2.void-return.json`
  - **TC-006550** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006550.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-006553** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe — TC-006553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006553.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006537** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed — TC-006537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006537.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006538** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed — TC-006538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006538.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006539** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed — TC-006539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006539.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006539.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006539.step2.reversal.json`
  - **TC-006540** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed — TC-006540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006540.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006540.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006540.step2.reversal.json`
  - **TC-006541** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed — TC-006541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006541.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006541.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006541.step2.totals.json`
  - **TC-006542** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed — TC-006542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006542.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
