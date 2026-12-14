# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-b270b74a8a` · Filter `full-atl105` · Selection `{"network": ["GASCARD"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:13:23.991237+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:13:26.048263+00:00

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
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021579 |  | PASS | test_data/TD-TC-021579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021580 |  | PASS | test_data/TD-TC-021580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021581 |  | PASS | step 1: test_data/TD-TC-021581.step1.auth-only.json; step 2: test_data/TD-TC-021581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021582 |  | PASS | step 1: test_data/TD-TC-021582.step1.auth-only.json; step 2: test_data/TD-TC-021582.step2.completion.json; step 3: test_data/TD-TC-021582.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021583 |  | PASS | step 1: test_data/TD-TC-021583.step1.auth-only.json; step 2: test_data/TD-TC-021583.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021584 |  | PASS | step 1: test_data/TD-TC-021584.step1.auth-only.json; step 2: test_data/TD-TC-021584.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021585 |  | PASS | step 1: test_data/TD-TC-021585.step1.auth-only.json; step 2: test_data/TD-TC-021585.step2.completion.json; step 3: test_data/TD-TC-021585.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021586 |  | PASS | step 1: test_data/TD-TC-021586.step1.auth-only.json; step 2: test_data/TD-TC-021586.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021587 |  | PASS | step 1: test_data/TD-TC-021587.step1.auth-only.json; step 2: test_data/TD-TC-021587.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021588 |  | PASS | test_data/TD-TC-021588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021631 |  | PASS | test_data/TD-TC-021631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021600 |  | PASS | test_data/TD-TC-021600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021601 |  | PASS | test_data/TD-TC-021601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021602 |  | PASS | step 1: test_data/TD-TC-021602.step1.auth-only.json; step 2: test_data/TD-TC-021602.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021603 |  | PASS | step 1: test_data/TD-TC-021603.step1.auth-only.json; step 2: test_data/TD-TC-021603.step2.completion.json; step 3: test_data/TD-TC-021603.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021604 |  | PASS | step 1: test_data/TD-TC-021604.step1.auth-only.json; step 2: test_data/TD-TC-021604.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021605 |  | PASS | step 1: test_data/TD-TC-021605.step1.auth-only.json; step 2: test_data/TD-TC-021605.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021606 |  | PASS | step 1: test_data/TD-TC-021606.step1.auth-only.json; step 2: test_data/TD-TC-021606.step2.completion.json; step 3: test_data/TD-TC-021606.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021607 |  | PASS | step 1: test_data/TD-TC-021607.step1.auth-only.json; step 2: test_data/TD-TC-021607.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021608 |  | PASS | step 1: test_data/TD-TC-021608.step1.auth-only.json; step 2: test_data/TD-TC-021608.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021609 |  | PASS | test_data/TD-TC-021609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021568 |  | PASS | test_data/TD-TC-021568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021569 |  | PASS | test_data/TD-TC-021569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021570 |  | PASS | step 1: test_data/TD-TC-021570.step1.auth-only.json; step 2: test_data/TD-TC-021570.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021571 |  | PASS | step 1: test_data/TD-TC-021571.step1.auth-only.json; step 2: test_data/TD-TC-021571.step2.completion.json; step 3: test_data/TD-TC-021571.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021572 |  | PASS | step 1: test_data/TD-TC-021572.step1.auth-only.json; step 2: test_data/TD-TC-021572.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021573 |  | PASS | step 1: test_data/TD-TC-021573.step1.auth-only.json; step 2: test_data/TD-TC-021573.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021574 |  | PASS | step 1: test_data/TD-TC-021574.step1.auth-only.json; step 2: test_data/TD-TC-021574.step2.completion.json; step 3: test_data/TD-TC-021574.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021575 |  | PASS | step 1: test_data/TD-TC-021575.step1.auth-only.json; step 2: test_data/TD-TC-021575.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021577 |  | PASS | step 1: test_data/TD-TC-021577.step1.auth-only.json; step 2: test_data/TD-TC-021577.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-021634 |  | PASS | test_data/TD-TC-021634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021589 |  | PASS | test_data/TD-TC-021589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021590 |  | PASS | test_data/TD-TC-021590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021591 |  | PASS | step 1: test_data/TD-TC-021591.step1.auth-only.json; step 2: test_data/TD-TC-021591.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021592 |  | PASS | step 1: test_data/TD-TC-021592.step1.auth-only.json; step 2: test_data/TD-TC-021592.step2.completion.json; step 3: test_data/TD-TC-021592.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021593 |  | PASS | step 1: test_data/TD-TC-021593.step1.auth-only.json; step 2: test_data/TD-TC-021593.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021594 |  | PASS | step 1: test_data/TD-TC-021594.step1.auth-only.json; step 2: test_data/TD-TC-021594.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021595 |  | PASS | step 1: test_data/TD-TC-021595.step1.auth-only.json; step 2: test_data/TD-TC-021595.step2.completion.json; step 3: test_data/TD-TC-021595.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021596 |  | PASS | step 1: test_data/TD-TC-021596.step1.auth-only.json; step 2: test_data/TD-TC-021596.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021598 |  | PASS | step 1: test_data/TD-TC-021598.step1.auth-only.json; step 2: test_data/TD-TC-021598.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-021599 |  | PASS | test_data/TD-TC-021599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-021633 |  | PASS | test_data/TD-TC-021633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021475 |  | PASS | test_data/TD-TC-021475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021477 |  | PASS | test_data/TD-TC-021477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021478 |  | PASS | test_data/TD-TC-021478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021479 |  | PASS | test_data/TD-TC-021479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021480 |  | PASS | test_data/TD-TC-021480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021482 |  | PASS | test_data/TD-TC-021482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021483 |  | PASS | test_data/TD-TC-021483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021488 |  | PASS | test_data/TD-TC-021488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021489 |  | PASS | test_data/TD-TC-021489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021490 |  | PASS | test_data/TD-TC-021490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021491 |  | PASS | test_data/TD-TC-021491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021494 |  | PASS | step 1: test_data/TD-TC-021494.step1.purchase.json; step 2: test_data/TD-TC-021494.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021495 |  | PASS | step 1: test_data/TD-TC-021495.step1.purchase.json; step 2: test_data/TD-TC-021495.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021496 |  | PASS | step 1: test_data/TD-TC-021496.step1.purchase.json; step 2: test_data/TD-TC-021496.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021497 |  | PASS | step 1: test_data/TD-TC-021497.step1.purchase.json; step 2: test_data/TD-TC-021497.step2.reversal.json; step 3: test_data/TD-TC-021497.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021498 |  | PASS | step 1: test_data/TD-TC-021498.step1.purchase.json; step 2: test_data/TD-TC-021498.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021501 |  | PASS | test_data/TD-TC-021501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021502 |  | PASS | test_data/TD-TC-021502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021504 |  | PASS | test_data/TD-TC-021504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021537 |  | PASS | test_data/TD-TC-021537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021539 |  | PASS | test_data/TD-TC-021539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021540 |  | PASS | test_data/TD-TC-021540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021541 |  | PASS | test_data/TD-TC-021541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021542 |  | PASS | test_data/TD-TC-021542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021544 |  | PASS | test_data/TD-TC-021544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021545 |  | PASS | test_data/TD-TC-021545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021550 |  | PASS | test_data/TD-TC-021550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021551 |  | PASS | test_data/TD-TC-021551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021552 |  | PASS | test_data/TD-TC-021552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021553 |  | PASS | test_data/TD-TC-021553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021556 |  | PASS | test_data/TD-TC-021556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021557 |  | PASS | step 1: test_data/TD-TC-021557.step1.purchase.json; step 2: test_data/TD-TC-021557.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021558 |  | PASS | step 1: test_data/TD-TC-021558.step1.purchase.json; step 2: test_data/TD-TC-021558.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021559 |  | PASS | step 1: test_data/TD-TC-021559.step1.purchase.json; step 2: test_data/TD-TC-021559.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021560 |  | PASS | step 1: test_data/TD-TC-021560.step1.purchase.json; step 2: test_data/TD-TC-021560.step2.reversal.json; step 3: test_data/TD-TC-021560.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021561 |  | PASS | step 1: test_data/TD-TC-021561.step1.purchase.json; step 2: test_data/TD-TC-021561.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021564 |  | PASS | test_data/TD-TC-021564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021565 |  | PASS | test_data/TD-TC-021565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021567 |  | PASS | test_data/TD-TC-021567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021435 |  | PASS | test_data/TD-TC-021435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021437 |  | PASS | test_data/TD-TC-021437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021438 |  | PASS | test_data/TD-TC-021438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021439 |  | PASS | test_data/TD-TC-021439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021440 |  | PASS | test_data/TD-TC-021440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021442 |  | PASS | test_data/TD-TC-021442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021443 |  | PASS | test_data/TD-TC-021443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021449 |  | PASS | test_data/TD-TC-021449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021450 |  | PASS | test_data/TD-TC-021450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021451 |  | PASS | test_data/TD-TC-021451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021452 |  | PASS | test_data/TD-TC-021452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021453 |  | PASS | test_data/TD-TC-021453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021456 |  | PASS | test_data/TD-TC-021456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021457 |  | PASS | test_data/TD-TC-021457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021458 |  | PASS | step 1: test_data/TD-TC-021458.step1.purchase.json; step 2: test_data/TD-TC-021458.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021459 |  | PASS | step 1: test_data/TD-TC-021459.step1.purchase.json; step 2: test_data/TD-TC-021459.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021460 |  | PASS | step 1: test_data/TD-TC-021460.step1.purchase.json; step 2: test_data/TD-TC-021460.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021461 |  | PASS | step 1: test_data/TD-TC-021461.step1.purchase.json; step 2: test_data/TD-TC-021461.step2.reversal.json; step 3: test_data/TD-TC-021461.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021462 |  | PASS | step 1: test_data/TD-TC-021462.step1.purchase.json; step 2: test_data/TD-TC-021462.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021466 |  | PASS | test_data/TD-TC-021466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021468 |  | PASS | test_data/TD-TC-021468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021469 |  | PASS | test_data/TD-TC-021469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021470 |  | PASS | test_data/TD-TC-021470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021471 |  | PASS | test_data/TD-TC-021471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021472 |  | PASS | test_data/TD-TC-021472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021473 |  | PASS | test_data/TD-TC-021473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021474 |  | PASS | test_data/TD-TC-021474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021505 |  | PASS | test_data/TD-TC-021505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021507 |  | PASS | test_data/TD-TC-021507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021508 |  | PASS | test_data/TD-TC-021508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021509 |  | PASS | test_data/TD-TC-021509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021510 |  | PASS | test_data/TD-TC-021510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021512 |  | PASS | test_data/TD-TC-021512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021513 |  | PASS | test_data/TD-TC-021513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021519 |  | PASS | test_data/TD-TC-021519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021520 |  | PASS | test_data/TD-TC-021520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021521 |  | PASS | test_data/TD-TC-021521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021522 |  | PASS | test_data/TD-TC-021522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021525 |  | PASS | test_data/TD-TC-021525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021526 |  | PASS | step 1: test_data/TD-TC-021526.step1.purchase.json; step 2: test_data/TD-TC-021526.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021527 |  | PASS | step 1: test_data/TD-TC-021527.step1.purchase.json; step 2: test_data/TD-TC-021527.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021528 |  | PASS | step 1: test_data/TD-TC-021528.step1.purchase.json; step 2: test_data/TD-TC-021528.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021529 |  | PASS | step 1: test_data/TD-TC-021529.step1.purchase.json; step 2: test_data/TD-TC-021529.step2.reversal.json; step 3: test_data/TD-TC-021529.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021530 |  | PASS | step 1: test_data/TD-TC-021530.step1.purchase.json; step 2: test_data/TD-TC-021530.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021533 |  | PASS | test_data/TD-TC-021533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021534 |  | PASS | test_data/TD-TC-021534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL | business_scenario | request | TC-021536 |  | PASS | test_data/TD-TC-021536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021616 |  | PASS | test_data/TD-TC-021616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021617 |  | PASS | step 1: test_data/TD-TC-021617.step1.return.json; step 2: test_data/TD-TC-021617.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021618 |  | PASS | step 1: test_data/TD-TC-021618.step1.return.json; step 2: test_data/TD-TC-021618.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021619 |  | PASS | step 1: test_data/TD-TC-021619.step1.return.json; step 2: test_data/TD-TC-021619.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021620 |  | PASS | test_data/TD-TC-021620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021626 |  | PASS | test_data/TD-TC-021626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021627 |  | PASS | step 1: test_data/TD-TC-021627.step1.return.json; step 2: test_data/TD-TC-021627.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021628 |  | PASS | step 1: test_data/TD-TC-021628.step1.return.json; step 2: test_data/TD-TC-021628.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021629 |  | PASS | step 1: test_data/TD-TC-021629.step1.return.json; step 2: test_data/TD-TC-021629.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021630 |  | PASS | test_data/TD-TC-021630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021610 |  | PASS | test_data/TD-TC-021610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021611 |  | PASS | step 1: test_data/TD-TC-021611.step1.return.json; step 2: test_data/TD-TC-021611.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021612 |  | PASS | step 1: test_data/TD-TC-021612.step1.return.json; step 2: test_data/TD-TC-021612.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021613 |  | PASS | step 1: test_data/TD-TC-021613.step1.return.json; step 2: test_data/TD-TC-021613.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021615 |  | PASS | step 1: test_data/TD-TC-021615.step1.return.json; step 2: test_data/TD-TC-021615.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021632 |  | PASS | test_data/TD-TC-021632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-021635 |  | PASS | test_data/TD-TC-021635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL | business_scenario | request | TC-021621 |  | PASS | test_data/TD-TC-021621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL | business_scenario | request | TC-021622 |  | PASS | step 1: test_data/TD-TC-021622.step1.return.json; step 2: test_data/TD-TC-021622.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL | business_scenario | request | TC-021623 |  | PASS | step 1: test_data/TD-TC-021623.step1.return.json; step 2: test_data/TD-TC-021623.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL | business_scenario | request | TC-021624 |  | PASS | step 1: test_data/TD-TC-021624.step1.return.json; step 2: test_data/TD-TC-021624.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL | business_scenario | request | TC-021625 |  | PASS | test_data/TD-TC-021625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E9C957CF | BUYPASS ATL105 Gascard Fleet | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-E9C957CF — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Gascard Fleet
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021579** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021579.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021580** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021580.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021581** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021581.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021581.step2.completion.json`
  - **TC-021582** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021582.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021582.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021582.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021582.step3.reversal.json`
  - **TC-021583** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021583.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021583.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021583.step2.completion.json`
  - **TC-021584** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021584.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021584.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021584.step2.completion.json`
  - **TC-021585** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021585.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021585.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021585.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021585.step3.totals.json`
  - **TC-021586** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021586.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021586.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021586.step2.totals.json`
  - **TC-021587** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021587.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021587.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021587.step2.completion.json`
  - **TC-021588** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021588.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021631** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe — TC-021631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021631.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021600** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021600.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021601** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021601.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021602** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021602.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021602.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021602.step2.completion.json`
  - **TC-021603** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021603.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021603.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021603.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021603.step3.reversal.json`
  - **TC-021604** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021604.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021604.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021604.step2.completion.json`
  - **TC-021605** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021605.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021605.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021605.step2.completion.json`
  - **TC-021606** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021606.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021606.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021606.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021606.step3.totals.json`
  - **TC-021607** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021607.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021607.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021607.step2.totals.json`
  - **TC-021608** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021608.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021608.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021608.step2.completion.json`
  - **TC-021609** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021609.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021568** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021568.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021569** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021569.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021570** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021570.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021570.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021570.step2.completion.json`
  - **TC-021571** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021571.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021571.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021571.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021571.step3.reversal.json`
  - **TC-021572** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021572.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021572.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021572.step2.completion.json`
  - **TC-021573** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021573.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021573.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021573.step2.completion.json`
  - **TC-021574** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021574.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021574.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021574.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021574.step3.totals.json`
  - **TC-021575** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021575.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021575.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021575.step2.totals.json`
  - **TC-021577** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021577.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021577.step2.completion.json`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021634** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe — TC-021634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021634.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021589** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021589.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021590** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021590.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021591** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021591.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021591.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021591.step2.completion.json`
  - **TC-021592** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021592.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021592.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021592.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021592.step3.reversal.json`
  - **TC-021593** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021593.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021593.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021593.step2.completion.json`
  - **TC-021594** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021594.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021594.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021594.step2.completion.json`
  - **TC-021595** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021595.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021595.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021595.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021595.step3.totals.json`
  - **TC-021596** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021596.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021596.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021596.step2.totals.json`
  - **TC-021598** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021598.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021598.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021598.step2.completion.json`
  - **TC-021599** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021599.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021633** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed — TC-021633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021633.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3081` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021475** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021475.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021477** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021477.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021478** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021478.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021479** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021479.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021480** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021480.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021482** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021482.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021483** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021483.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021488** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021488.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021489** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021489.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021490** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021490.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021491** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021491.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021494** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021494.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021494.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021494.step2.reversal.json`
  - **TC-021495** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021495.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021495.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021495.step2.void.json`
  - **TC-021496** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021496.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021496.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021496.step2.split-tender.json`
  - **TC-021497** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021497.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021497.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021497.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021497.step3.totals.json`
  - **TC-021498** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021498.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021498.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021498.step2.totals.json`
  - **TC-021501** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021501.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021502** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021502.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021504** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021504.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021537** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021537.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021539** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021539.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021540** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021540.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021541** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021541.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021542** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021542.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021544** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021544.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021545** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021545.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021550** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021550.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021551** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021551.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021552** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021552.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021553** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021553.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021556** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021556.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021557** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021557.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021557.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021557.step2.reversal.json`
  - **TC-021558** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021558.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021558.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021558.step2.void.json`
  - **TC-021559** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021559.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021559.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021559.step2.split-tender.json`
  - **TC-021560** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021560.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021560.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021560.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021560.step3.totals.json`
  - **TC-021561** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021561.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021561.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021561.step2.totals.json`
  - **TC-021564** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021564.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021565** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021565.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021567** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021567.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021435** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021435.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021437** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021437.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021438** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021438.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021439** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021439.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021440** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021440.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021442** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021442.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021443** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021443.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021449** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021449.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021450** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021450.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021451** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021451.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021452** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021452.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021453** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021453.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021456** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021456.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021457** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021457.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021458** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021458.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021458.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021458.step2.reversal.json`
  - **TC-021459** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021459.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021459.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021459.step2.void.json`
  - **TC-021460** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021460.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021460.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021460.step2.split-tender.json`
  - **TC-021461** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021461.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021461.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021461.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021461.step3.totals.json`
  - **TC-021462** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021462.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021462.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021462.step2.totals.json`
  - **TC-021466** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021466.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021468** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021468.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021469** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021469.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021470** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021470.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021471** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021471.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021472** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021472.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021473** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021473.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021474** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe — TC-021474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021474.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021505** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021505.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021507** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021507.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021508** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021508.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021509** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021509.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021510** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021510.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021512** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021512.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021513** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021513.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021519** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021519.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021520** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021520.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021521** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021521.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021522** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021522.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021525** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021525.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021526** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021526.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021526.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021526.step2.reversal.json`
  - **TC-021527** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021527.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021527.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021527.step2.void.json`
  - **TC-021528** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021528.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021528.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021528.step2.split-tender.json`
  - **TC-021529** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021529.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021529.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021529.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021529.step3.totals.json`
  - **TC-021530** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021530.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021530.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021530.step2.totals.json`
  - **TC-021533** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021533.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021534** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021534.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021536** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed — TC-021536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021536.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021616** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021616.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021617** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021617.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021617.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021617.step2.reversal.json`
  - **TC-021618** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021618.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021618.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021618.step2.reversal.json`
  - **TC-021619** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021619.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021619.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021619.step2.totals.json`
  - **TC-021620** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021620.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021626** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021626.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021627** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021627.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021627.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021627.step2.reversal.json`
  - **TC-021628** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021628.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021628.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021628.step2.reversal.json`
  - **TC-021629** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021629.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021629.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021629.step2.totals.json`
  - **TC-021630** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021630.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021610** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021610.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021611** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021611.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021611.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021611.step2.reversal.json`
  - **TC-021612** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021612.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021612.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021612.step2.reversal.json`
  - **TC-021613** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021613.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021613.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021613.step2.totals.json`
  - **TC-021615** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021615.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021615.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021615.step2.void-return.json`
  - **TC-021632** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021632.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-021635** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe — TC-021635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021635.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021621** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed — TC-021621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021621.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021622** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed — TC-021622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021622.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021622.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021622.step2.reversal.json`
  - **TC-021623** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed — TC-021623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021623.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021623.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021623.step2.reversal.json`
  - **TC-021624** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed — TC-021624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021624.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021624.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021624.step2.totals.json`
  - **TC-021625** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed — TC-021625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021625.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7081` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
