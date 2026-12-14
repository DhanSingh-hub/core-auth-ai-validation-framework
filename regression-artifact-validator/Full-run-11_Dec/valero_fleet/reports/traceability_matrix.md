# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-6372825dc5` · Filter `full-atl105` · Selection `{"network": ["VALERO"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:06:09.495821+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:06:11.685200+00:00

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
| Total scenarios / test cases | 88 / 150 |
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
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003516 |  | PASS | test_data/TD-TC-003516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003517 |  | PASS | test_data/TD-TC-003517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003518 |  | PASS | step 1: test_data/TD-TC-003518.step1.auth-only.json; step 2: test_data/TD-TC-003518.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003519 |  | PASS | step 1: test_data/TD-TC-003519.step1.auth-only.json; step 2: test_data/TD-TC-003519.step2.completion.json; step 3: test_data/TD-TC-003519.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003520 |  | PASS | step 1: test_data/TD-TC-003520.step1.auth-only.json; step 2: test_data/TD-TC-003520.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003521 |  | PASS | step 1: test_data/TD-TC-003521.step1.auth-only.json; step 2: test_data/TD-TC-003521.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003522 |  | PASS | step 1: test_data/TD-TC-003522.step1.auth-only.json; step 2: test_data/TD-TC-003522.step2.completion.json; step 3: test_data/TD-TC-003522.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003523 |  | PASS | step 1: test_data/TD-TC-003523.step1.auth-only.json; step 2: test_data/TD-TC-003523.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003524 |  | PASS | step 1: test_data/TD-TC-003524.step1.auth-only.json; step 2: test_data/TD-TC-003524.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003525 |  | PASS | test_data/TD-TC-003525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003568 |  | PASS | test_data/TD-TC-003568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003537 |  | PASS | test_data/TD-TC-003537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003538 |  | PASS | test_data/TD-TC-003538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003539 |  | PASS | step 1: test_data/TD-TC-003539.step1.auth-only.json; step 2: test_data/TD-TC-003539.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003540 |  | PASS | step 1: test_data/TD-TC-003540.step1.auth-only.json; step 2: test_data/TD-TC-003540.step2.completion.json; step 3: test_data/TD-TC-003540.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003541 |  | PASS | step 1: test_data/TD-TC-003541.step1.auth-only.json; step 2: test_data/TD-TC-003541.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003542 |  | PASS | step 1: test_data/TD-TC-003542.step1.auth-only.json; step 2: test_data/TD-TC-003542.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003543 |  | PASS | step 1: test_data/TD-TC-003543.step1.auth-only.json; step 2: test_data/TD-TC-003543.step2.completion.json; step 3: test_data/TD-TC-003543.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003544 |  | PASS | step 1: test_data/TD-TC-003544.step1.auth-only.json; step 2: test_data/TD-TC-003544.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003545 |  | PASS | step 1: test_data/TD-TC-003545.step1.auth-only.json; step 2: test_data/TD-TC-003545.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003546 |  | PASS | test_data/TD-TC-003546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003505 |  | PASS | test_data/TD-TC-003505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003506 |  | PASS | test_data/TD-TC-003506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003507 |  | PASS | step 1: test_data/TD-TC-003507.step1.auth-only.json; step 2: test_data/TD-TC-003507.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003508 |  | PASS | step 1: test_data/TD-TC-003508.step1.auth-only.json; step 2: test_data/TD-TC-003508.step2.completion.json; step 3: test_data/TD-TC-003508.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003509 |  | PASS | step 1: test_data/TD-TC-003509.step1.auth-only.json; step 2: test_data/TD-TC-003509.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003510 |  | PASS | step 1: test_data/TD-TC-003510.step1.auth-only.json; step 2: test_data/TD-TC-003510.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003511 |  | PASS | step 1: test_data/TD-TC-003511.step1.auth-only.json; step 2: test_data/TD-TC-003511.step2.completion.json; step 3: test_data/TD-TC-003511.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003512 |  | PASS | step 1: test_data/TD-TC-003512.step1.auth-only.json; step 2: test_data/TD-TC-003512.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003514 |  | PASS | step 1: test_data/TD-TC-003514.step1.auth-only.json; step 2: test_data/TD-TC-003514.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-003571 |  | PASS | test_data/TD-TC-003571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003526 |  | PASS | test_data/TD-TC-003526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003527 |  | PASS | test_data/TD-TC-003527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003528 |  | PASS | step 1: test_data/TD-TC-003528.step1.auth-only.json; step 2: test_data/TD-TC-003528.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003529 |  | PASS | step 1: test_data/TD-TC-003529.step1.auth-only.json; step 2: test_data/TD-TC-003529.step2.completion.json; step 3: test_data/TD-TC-003529.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003530 |  | PASS | step 1: test_data/TD-TC-003530.step1.auth-only.json; step 2: test_data/TD-TC-003530.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003531 |  | PASS | step 1: test_data/TD-TC-003531.step1.auth-only.json; step 2: test_data/TD-TC-003531.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003532 |  | PASS | step 1: test_data/TD-TC-003532.step1.auth-only.json; step 2: test_data/TD-TC-003532.step2.completion.json; step 3: test_data/TD-TC-003532.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003533 |  | PASS | step 1: test_data/TD-TC-003533.step1.auth-only.json; step 2: test_data/TD-TC-003533.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003535 |  | PASS | step 1: test_data/TD-TC-003535.step1.auth-only.json; step 2: test_data/TD-TC-003535.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003536 |  | PASS | test_data/TD-TC-003536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-003570 |  | PASS | test_data/TD-TC-003570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003412 |  | PASS | test_data/TD-TC-003412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003414 |  | PASS | test_data/TD-TC-003414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003415 |  | PASS | test_data/TD-TC-003415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003416 |  | PASS | test_data/TD-TC-003416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003417 |  | PASS | test_data/TD-TC-003417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003419 |  | PASS | test_data/TD-TC-003419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003420 |  | PASS | test_data/TD-TC-003420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003425 |  | PASS | test_data/TD-TC-003425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003426 |  | PASS | test_data/TD-TC-003426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003427 |  | PASS | test_data/TD-TC-003427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003428 |  | PASS | test_data/TD-TC-003428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003431 |  | PASS | step 1: test_data/TD-TC-003431.step1.purchase.json; step 2: test_data/TD-TC-003431.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003432 |  | PASS | step 1: test_data/TD-TC-003432.step1.purchase.json; step 2: test_data/TD-TC-003432.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003433 |  | PASS | step 1: test_data/TD-TC-003433.step1.purchase.json; step 2: test_data/TD-TC-003433.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003434 |  | PASS | step 1: test_data/TD-TC-003434.step1.purchase.json; step 2: test_data/TD-TC-003434.step2.reversal.json; step 3: test_data/TD-TC-003434.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003435 |  | PASS | step 1: test_data/TD-TC-003435.step1.purchase.json; step 2: test_data/TD-TC-003435.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003438 |  | PASS | test_data/TD-TC-003438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003439 |  | PASS | test_data/TD-TC-003439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003441 |  | PASS | test_data/TD-TC-003441.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003474 |  | PASS | test_data/TD-TC-003474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003476 |  | PASS | test_data/TD-TC-003476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003477 |  | PASS | test_data/TD-TC-003477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003478 |  | PASS | test_data/TD-TC-003478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003479 |  | PASS | test_data/TD-TC-003479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003481 |  | PASS | test_data/TD-TC-003481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003482 |  | PASS | test_data/TD-TC-003482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003487 |  | PASS | test_data/TD-TC-003487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003488 |  | PASS | test_data/TD-TC-003488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003489 |  | PASS | test_data/TD-TC-003489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003490 |  | PASS | test_data/TD-TC-003490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003493 |  | PASS | test_data/TD-TC-003493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003494 |  | PASS | step 1: test_data/TD-TC-003494.step1.purchase.json; step 2: test_data/TD-TC-003494.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003495 |  | PASS | step 1: test_data/TD-TC-003495.step1.purchase.json; step 2: test_data/TD-TC-003495.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003496 |  | PASS | step 1: test_data/TD-TC-003496.step1.purchase.json; step 2: test_data/TD-TC-003496.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003497 |  | PASS | step 1: test_data/TD-TC-003497.step1.purchase.json; step 2: test_data/TD-TC-003497.step2.reversal.json; step 3: test_data/TD-TC-003497.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003498 |  | PASS | step 1: test_data/TD-TC-003498.step1.purchase.json; step 2: test_data/TD-TC-003498.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003501 |  | PASS | test_data/TD-TC-003501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003502 |  | PASS | test_data/TD-TC-003502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003504 |  | PASS | test_data/TD-TC-003504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003372 |  | PASS | test_data/TD-TC-003372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003374 |  | PASS | test_data/TD-TC-003374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003375 |  | PASS | test_data/TD-TC-003375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003376 |  | PASS | test_data/TD-TC-003376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003377 |  | PASS | test_data/TD-TC-003377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003379 |  | PASS | test_data/TD-TC-003379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003380 |  | PASS | test_data/TD-TC-003380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003386 |  | PASS | test_data/TD-TC-003386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003387 |  | PASS | test_data/TD-TC-003387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003388 |  | PASS | test_data/TD-TC-003388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003389 |  | PASS | test_data/TD-TC-003389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003390 |  | PASS | test_data/TD-TC-003390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003393 |  | PASS | test_data/TD-TC-003393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003394 |  | PASS | test_data/TD-TC-003394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003395 |  | PASS | step 1: test_data/TD-TC-003395.step1.purchase.json; step 2: test_data/TD-TC-003395.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003396 |  | PASS | step 1: test_data/TD-TC-003396.step1.purchase.json; step 2: test_data/TD-TC-003396.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003397 |  | PASS | step 1: test_data/TD-TC-003397.step1.purchase.json; step 2: test_data/TD-TC-003397.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003398 |  | PASS | step 1: test_data/TD-TC-003398.step1.purchase.json; step 2: test_data/TD-TC-003398.step2.reversal.json; step 3: test_data/TD-TC-003398.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003399 |  | PASS | step 1: test_data/TD-TC-003399.step1.purchase.json; step 2: test_data/TD-TC-003399.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003403 |  | PASS | test_data/TD-TC-003403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003405 |  | PASS | test_data/TD-TC-003405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003406 |  | PASS | test_data/TD-TC-003406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003407 |  | PASS | test_data/TD-TC-003407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003408 |  | PASS | test_data/TD-TC-003408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003409 |  | PASS | test_data/TD-TC-003409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003410 |  | PASS | test_data/TD-TC-003410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003411 |  | PASS | test_data/TD-TC-003411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003442 |  | PASS | test_data/TD-TC-003442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003444 |  | PASS | test_data/TD-TC-003444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003445 |  | PASS | test_data/TD-TC-003445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003446 |  | PASS | test_data/TD-TC-003446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003447 |  | PASS | test_data/TD-TC-003447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003449 |  | PASS | test_data/TD-TC-003449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003450 |  | PASS | test_data/TD-TC-003450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003456 |  | PASS | test_data/TD-TC-003456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003457 |  | PASS | test_data/TD-TC-003457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003458 |  | PASS | test_data/TD-TC-003458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003459 |  | PASS | test_data/TD-TC-003459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003462 |  | PASS | test_data/TD-TC-003462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003463 |  | PASS | step 1: test_data/TD-TC-003463.step1.purchase.json; step 2: test_data/TD-TC-003463.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003464 |  | PASS | step 1: test_data/TD-TC-003464.step1.purchase.json; step 2: test_data/TD-TC-003464.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003465 |  | PASS | step 1: test_data/TD-TC-003465.step1.purchase.json; step 2: test_data/TD-TC-003465.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003466 |  | PASS | step 1: test_data/TD-TC-003466.step1.purchase.json; step 2: test_data/TD-TC-003466.step2.reversal.json; step 3: test_data/TD-TC-003466.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003467 |  | PASS | step 1: test_data/TD-TC-003467.step1.purchase.json; step 2: test_data/TD-TC-003467.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003470 |  | PASS | test_data/TD-TC-003470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003471 |  | PASS | test_data/TD-TC-003471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003473 |  | PASS | test_data/TD-TC-003473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003553 |  | PASS | test_data/TD-TC-003553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003554 |  | PASS | step 1: test_data/TD-TC-003554.step1.return.json; step 2: test_data/TD-TC-003554.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003555 |  | PASS | step 1: test_data/TD-TC-003555.step1.return.json; step 2: test_data/TD-TC-003555.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003556 |  | PASS | step 1: test_data/TD-TC-003556.step1.return.json; step 2: test_data/TD-TC-003556.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003557 |  | PASS | test_data/TD-TC-003557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003563 |  | PASS | test_data/TD-TC-003563.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003564 |  | PASS | step 1: test_data/TD-TC-003564.step1.return.json; step 2: test_data/TD-TC-003564.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003565 |  | PASS | step 1: test_data/TD-TC-003565.step1.return.json; step 2: test_data/TD-TC-003565.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003566 |  | PASS | step 1: test_data/TD-TC-003566.step1.return.json; step 2: test_data/TD-TC-003566.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003567 |  | PASS | test_data/TD-TC-003567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003547 |  | PASS | test_data/TD-TC-003547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003548 |  | PASS | step 1: test_data/TD-TC-003548.step1.return.json; step 2: test_data/TD-TC-003548.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003549 |  | PASS | step 1: test_data/TD-TC-003549.step1.return.json; step 2: test_data/TD-TC-003549.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003550 |  | PASS | step 1: test_data/TD-TC-003550.step1.return.json; step 2: test_data/TD-TC-003550.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003552 |  | PASS | step 1: test_data/TD-TC-003552.step1.return.json; step 2: test_data/TD-TC-003552.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003569 |  | PASS | test_data/TD-TC-003569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003572 |  | PASS | test_data/TD-TC-003572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL | business_scenario | request | TC-003558 |  | PASS | test_data/TD-TC-003558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL | business_scenario | request | TC-003559 |  | PASS | step 1: test_data/TD-TC-003559.step1.return.json; step 2: test_data/TD-TC-003559.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL | business_scenario | request | TC-003560 |  | PASS | step 1: test_data/TD-TC-003560.step1.return.json; step 2: test_data/TD-TC-003560.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL | business_scenario | request | TC-003561 |  | PASS | step 1: test_data/TD-TC-003561.step1.return.json; step 2: test_data/TD-TC-003561.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL | business_scenario | request | TC-003562 |  | PASS | test_data/TD-TC-003562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CB8152F9 | BUYPASS ATL105 Valero Fleet | TS-ATL105-FLEET-VALERO-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-CB8152F9 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Valero Fleet
Segment `UNMAPPED` · Source page 521 · Derivation `business_requirement`

- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003516** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003516.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003517** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003517.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003518** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003518.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003518.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003518.step2.completion.json`
  - **TC-003519** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003519.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003519.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003519.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003519.step3.reversal.json`
  - **TC-003520** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003520.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003520.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003520.step2.completion.json`
  - **TC-003521** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003521.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003521.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003521.step2.completion.json`
  - **TC-003522** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003522.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003522.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003522.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003522.step3.totals.json`
  - **TC-003523** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003523.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003523.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003523.step2.totals.json`
  - **TC-003524** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003524.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003524.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003524.step2.completion.json`
  - **TC-003525** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003525.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003568** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe — TC-003568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003568.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003537** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003537.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003538** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003538.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003539** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003539.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003539.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003539.step2.completion.json`
  - **TC-003540** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003540.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003540.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003540.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003540.step3.reversal.json`
  - **TC-003541** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003541.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003541.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003541.step2.completion.json`
  - **TC-003542** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003542.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003542.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003542.step2.completion.json`
  - **TC-003543** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003543.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003543.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003543.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003543.step3.totals.json`
  - **TC-003544** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003544.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003544.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003544.step2.totals.json`
  - **TC-003545** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003545.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003545.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003545.step2.completion.json`
  - **TC-003546** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device — TC-003546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003546.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003505** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003505.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003506** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003506.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003507** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003507.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003507.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003507.step2.completion.json`
  - **TC-003508** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003508.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003508.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003508.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003508.step3.reversal.json`
  - **TC-003509** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003509.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003509.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003509.step2.completion.json`
  - **TC-003510** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003510.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003510.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003510.step2.completion.json`
  - **TC-003511** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003511.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003511.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003511.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003511.step3.totals.json`
  - **TC-003512** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003512.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003512.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003512.step2.totals.json`
  - **TC-003514** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003514.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003514.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003514.step2.completion.json`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003571** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe — TC-003571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003571.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003526** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003526.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003527** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003527.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003528** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003528.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003528.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003528.step2.completion.json`
  - **TC-003529** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003529.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003529.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003529.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003529.step3.reversal.json`
  - **TC-003530** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003530.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003530.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003530.step2.completion.json`
  - **TC-003531** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003531.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003531.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003531.step2.completion.json`
  - **TC-003532** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003532.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003532.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003532.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003532.step3.totals.json`
  - **TC-003533** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003533.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003533.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003533.step2.totals.json`
  - **TC-003535** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003535.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003535.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003535.step2.completion.json`
  - **TC-003536** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003536.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003570** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed — TC-003570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003570.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3070` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003412** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003412.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003414** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003414.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003415** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003415.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003416** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003416.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003417** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003417.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003419** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003419.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003420** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003420.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003425** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003425.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003426** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003426.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003427** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003427.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003428** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003428.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003431** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003431.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003431.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003431.step2.reversal.json`
  - **TC-003432** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003432.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003432.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003432.step2.void.json`
  - **TC-003433** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003433.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003433.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003433.step2.split-tender.json`
  - **TC-003434** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003434.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003434.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003434.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003434.step3.totals.json`
  - **TC-003435** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003435.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003435.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003435.step2.totals.json`
  - **TC-003438** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003438.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003439** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003439.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003441** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-003441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003441.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003474** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003474.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003476** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003476.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003477** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003477.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003478** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003478.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003479** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003479.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003481** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003481.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003482** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003482.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003487** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003487.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003488** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003488.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003489** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003489.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003490** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003490.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003493** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003493.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003494** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003494.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003494.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003494.step2.reversal.json`
  - **TC-003495** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003495.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003495.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003495.step2.void.json`
  - **TC-003496** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003496.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003496.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003496.step2.split-tender.json`
  - **TC-003497** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003497.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003497.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003497.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003497.step3.totals.json`
  - **TC-003498** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003498.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003498.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003498.step2.totals.json`
  - **TC-003501** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003501.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003502** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003502.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003504** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-003504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003504.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003372** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003372.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003374** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003374.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003375** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003375.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003376** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003376.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003377** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003377.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003379** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003379.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003380** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003380.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003386** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003386.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003387** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003387.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003388** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003388.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003389** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003389.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003390** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003390.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003393** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003393.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003394** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003394.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003395** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003395.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003395.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003395.step2.reversal.json`
  - **TC-003396** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003396.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003396.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003396.step2.void.json`
  - **TC-003397** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003397.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003397.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003397.step2.split-tender.json`
  - **TC-003398** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003398.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003398.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003398.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003398.step3.totals.json`
  - **TC-003399** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003399.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003399.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003399.step2.totals.json`
  - **TC-003403** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003403.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003405** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003405.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003406** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003406.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003407** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003407.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003408** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003408.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003409** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003409.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003410** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003410.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003411** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe — TC-003411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003411.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003442** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003442.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003444** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003444.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003445** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003445.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003446** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003446.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003447** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003447.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003449** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003449.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003450** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003450.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003456** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003456.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003457** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003457.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003458** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003458.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003459** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003459.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003462** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003462.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003463** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003463.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003463.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003463.step2.reversal.json`
  - **TC-003464** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003464.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003464.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003464.step2.void.json`
  - **TC-003465** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003465.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003465.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003465.step2.split-tender.json`
  - **TC-003466** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003466.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003466.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003466.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003466.step3.totals.json`
  - **TC-003467** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003467.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003467.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003467.step2.totals.json`
  - **TC-003470** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003470.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003471** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003471.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003473** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed — TC-003473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003473.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003553** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe — TC-003553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003553.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003554** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe — TC-003554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003554.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003554.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003554.step2.reversal.json`
  - **TC-003555** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe — TC-003555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003555.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003555.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003555.step2.reversal.json`
  - **TC-003556** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe — TC-003556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003556.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003556.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003556.step2.totals.json`
  - **TC-003557** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe — TC-003557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003557.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003563** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-003563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003563.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003564** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-003564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003564.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003564.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003564.step2.reversal.json`
  - **TC-003565** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-003565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003565.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003565.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003565.step2.reversal.json`
  - **TC-003566** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-003566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003566.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003566.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003566.step2.totals.json`
  - **TC-003567** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-003567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003567.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003547** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003547.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003548** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003548.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003548.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003548.step2.reversal.json`
  - **TC-003549** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003549.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003549.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003549.step2.reversal.json`
  - **TC-003550** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003550.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003550.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003550.step2.totals.json`
  - **TC-003552** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003552.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003552.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003552.step2.void-return.json`
  - **TC-003569** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003569.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-003572** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe — TC-003572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003572.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003558** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed — TC-003558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003558.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003559** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed — TC-003559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003559.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003559.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003559.step2.reversal.json`
  - **TC-003560** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed — TC-003560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003560.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003560.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003560.step2.reversal.json`
  - **TC-003561** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed — TC-003561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003561.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003561.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003561.step2.totals.json`
  - **TC-003562** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed — TC-003562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003562.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7070` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VALERO-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
