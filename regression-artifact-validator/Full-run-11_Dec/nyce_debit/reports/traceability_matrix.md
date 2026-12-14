# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-8a95a45b41` · Filter `full-atl105` · Selection `{"network": ["NYCE"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:49:13.551518+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:49:15.038584+00:00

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
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009538 |  | PASS | test_data/TD-TC-009538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009539 |  | PASS | test_data/TD-TC-009539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009540 |  | PASS | test_data/TD-TC-009540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009541 |  | PASS | test_data/TD-TC-009541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009542 |  | PASS | step 1: test_data/TD-TC-009542.step1.auth-only.json; step 2: test_data/TD-TC-009542.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009543 |  | PASS | step 1: test_data/TD-TC-009543.step1.auth-only.json; step 2: test_data/TD-TC-009543.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009544 |  | PASS | step 1: test_data/TD-TC-009544.step1.auth-only.json; step 2: test_data/TD-TC-009544.step2.completion.json; step 3: test_data/TD-TC-009544.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009545 |  | PASS | step 1: test_data/TD-TC-009545.step1.auth-only.json; step 2: test_data/TD-TC-009545.step2.completion.json; step 3: test_data/TD-TC-009545.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009546 |  | PASS | step 1: test_data/TD-TC-009546.step1.auth-only.json; step 2: test_data/TD-TC-009546.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009547 |  | PASS | step 1: test_data/TD-TC-009547.step1.auth-only.json; step 2: test_data/TD-TC-009547.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009548 |  | PASS | step 1: test_data/TD-TC-009548.step1.auth-only.json; step 2: test_data/TD-TC-009548.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009549 |  | PASS | step 1: test_data/TD-TC-009549.step1.auth-only.json; step 2: test_data/TD-TC-009549.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009550 |  | PASS | step 1: test_data/TD-TC-009550.step1.auth-only.json; step 2: test_data/TD-TC-009550.step2.cancellation.json; step 3: test_data/TD-TC-009550.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009551 |  | PASS | step 1: test_data/TD-TC-009551.step1.auth-only.json; step 2: test_data/TD-TC-009551.step2.cancellation.json; step 3: test_data/TD-TC-009551.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009552 |  | PASS | step 1: test_data/TD-TC-009552.step1.auth-only.json; step 2: test_data/TD-TC-009552.step2.completion.json; step 3: test_data/TD-TC-009552.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009553 |  | PASS | step 1: test_data/TD-TC-009553.step1.auth-only.json; step 2: test_data/TD-TC-009553.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009554 |  | PASS | step 1: test_data/TD-TC-009554.step1.auth-only.json; step 2: test_data/TD-TC-009554.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009555 |  | PASS | test_data/TD-TC-009555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009574 |  | PASS | test_data/TD-TC-009574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009575 |  | PASS | test_data/TD-TC-009575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009576 |  | PASS | test_data/TD-TC-009576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009577 |  | PASS | test_data/TD-TC-009577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009578 |  | PASS | step 1: test_data/TD-TC-009578.step1.auth-only.json; step 2: test_data/TD-TC-009578.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009579 |  | PASS | step 1: test_data/TD-TC-009579.step1.auth-only.json; step 2: test_data/TD-TC-009579.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009580 |  | PASS | step 1: test_data/TD-TC-009580.step1.auth-only.json; step 2: test_data/TD-TC-009580.step2.completion.json; step 3: test_data/TD-TC-009580.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009581 |  | PASS | step 1: test_data/TD-TC-009581.step1.auth-only.json; step 2: test_data/TD-TC-009581.step2.completion.json; step 3: test_data/TD-TC-009581.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009582 |  | PASS | step 1: test_data/TD-TC-009582.step1.auth-only.json; step 2: test_data/TD-TC-009582.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009583 |  | PASS | step 1: test_data/TD-TC-009583.step1.auth-only.json; step 2: test_data/TD-TC-009583.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009584 |  | PASS | step 1: test_data/TD-TC-009584.step1.auth-only.json; step 2: test_data/TD-TC-009584.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009585 |  | PASS | step 1: test_data/TD-TC-009585.step1.auth-only.json; step 2: test_data/TD-TC-009585.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009586 |  | PASS | step 1: test_data/TD-TC-009586.step1.auth-only.json; step 2: test_data/TD-TC-009586.step2.cancellation.json; step 3: test_data/TD-TC-009586.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009587 |  | PASS | step 1: test_data/TD-TC-009587.step1.auth-only.json; step 2: test_data/TD-TC-009587.step2.cancellation.json; step 3: test_data/TD-TC-009587.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009588 |  | PASS | step 1: test_data/TD-TC-009588.step1.auth-only.json; step 2: test_data/TD-TC-009588.step2.completion.json; step 3: test_data/TD-TC-009588.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009589 |  | PASS | step 1: test_data/TD-TC-009589.step1.auth-only.json; step 2: test_data/TD-TC-009589.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009590 |  | PASS | step 1: test_data/TD-TC-009590.step1.auth-only.json; step 2: test_data/TD-TC-009590.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-009591 |  | PASS | test_data/TD-TC-009591.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009478 |  | PASS | test_data/TD-TC-009478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009479 |  | PASS | test_data/TD-TC-009479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009480 |  | PASS | test_data/TD-TC-009480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009481 |  | PASS | test_data/TD-TC-009481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009482 |  | PASS | step 1: test_data/TD-TC-009482.step1.auth-only.json; step 2: test_data/TD-TC-009482.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009483 |  | PASS | step 1: test_data/TD-TC-009483.step1.auth-only.json; step 2: test_data/TD-TC-009483.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009484 |  | PASS | step 1: test_data/TD-TC-009484.step1.auth-only.json; step 2: test_data/TD-TC-009484.step2.completion.json; step 3: test_data/TD-TC-009484.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009485 |  | PASS | step 1: test_data/TD-TC-009485.step1.auth-only.json; step 2: test_data/TD-TC-009485.step2.completion.json; step 3: test_data/TD-TC-009485.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009486 |  | PASS | step 1: test_data/TD-TC-009486.step1.auth-only.json; step 2: test_data/TD-TC-009486.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009487 |  | PASS | step 1: test_data/TD-TC-009487.step1.auth-only.json; step 2: test_data/TD-TC-009487.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009488 |  | PASS | step 1: test_data/TD-TC-009488.step1.auth-only.json; step 2: test_data/TD-TC-009488.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009489 |  | PASS | step 1: test_data/TD-TC-009489.step1.auth-only.json; step 2: test_data/TD-TC-009489.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009490 |  | PASS | step 1: test_data/TD-TC-009490.step1.auth-only.json; step 2: test_data/TD-TC-009490.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009491 |  | PASS | step 1: test_data/TD-TC-009491.step1.auth-only.json; step 2: test_data/TD-TC-009491.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009492 |  | PASS | step 1: test_data/TD-TC-009492.step1.auth-only.json; step 2: test_data/TD-TC-009492.step2.cancellation.json; step 3: test_data/TD-TC-009492.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009493 |  | PASS | step 1: test_data/TD-TC-009493.step1.auth-only.json; step 2: test_data/TD-TC-009493.step2.cancellation.json; step 3: test_data/TD-TC-009493.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009494 |  | PASS | step 1: test_data/TD-TC-009494.step1.auth-only.json; step 2: test_data/TD-TC-009494.step2.completion.json; step 3: test_data/TD-TC-009494.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009495 |  | PASS | step 1: test_data/TD-TC-009495.step1.auth-only.json; step 2: test_data/TD-TC-009495.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009496 |  | PASS | test_data/TD-TC-009496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009497 |  | PASS | step 1: test_data/TD-TC-009497.step1.auth-only.json; step 2: test_data/TD-TC-009497.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-009678 |  | PASS | test_data/TD-TC-009678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009499 |  | PASS | test_data/TD-TC-009499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009500 |  | PASS | test_data/TD-TC-009500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009501 |  | PASS | test_data/TD-TC-009501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009502 |  | PASS | test_data/TD-TC-009502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009503 |  | PASS | step 1: test_data/TD-TC-009503.step1.auth-only.json; step 2: test_data/TD-TC-009503.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009504 |  | PASS | step 1: test_data/TD-TC-009504.step1.auth-only.json; step 2: test_data/TD-TC-009504.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009505 |  | PASS | step 1: test_data/TD-TC-009505.step1.auth-only.json; step 2: test_data/TD-TC-009505.step2.completion.json; step 3: test_data/TD-TC-009505.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009506 |  | PASS | step 1: test_data/TD-TC-009506.step1.auth-only.json; step 2: test_data/TD-TC-009506.step2.completion.json; step 3: test_data/TD-TC-009506.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009507 |  | PASS | step 1: test_data/TD-TC-009507.step1.auth-only.json; step 2: test_data/TD-TC-009507.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009508 |  | PASS | step 1: test_data/TD-TC-009508.step1.auth-only.json; step 2: test_data/TD-TC-009508.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009509 |  | PASS | step 1: test_data/TD-TC-009509.step1.auth-only.json; step 2: test_data/TD-TC-009509.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009510 |  | PASS | step 1: test_data/TD-TC-009510.step1.auth-only.json; step 2: test_data/TD-TC-009510.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009511 |  | PASS | step 1: test_data/TD-TC-009511.step1.auth-only.json; step 2: test_data/TD-TC-009511.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009512 |  | PASS | step 1: test_data/TD-TC-009512.step1.auth-only.json; step 2: test_data/TD-TC-009512.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009513 |  | PASS | step 1: test_data/TD-TC-009513.step1.auth-only.json; step 2: test_data/TD-TC-009513.step2.cancellation.json; step 3: test_data/TD-TC-009513.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009514 |  | PASS | step 1: test_data/TD-TC-009514.step1.auth-only.json; step 2: test_data/TD-TC-009514.step2.cancellation.json; step 3: test_data/TD-TC-009514.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009515 |  | PASS | step 1: test_data/TD-TC-009515.step1.auth-only.json; step 2: test_data/TD-TC-009515.step2.completion.json; step 3: test_data/TD-TC-009515.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009516 |  | PASS | step 1: test_data/TD-TC-009516.step1.auth-only.json; step 2: test_data/TD-TC-009516.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009517 |  | PASS | test_data/TD-TC-009517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009518 |  | PASS | step 1: test_data/TD-TC-009518.step1.auth-only.json; step 2: test_data/TD-TC-009518.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009668 |  | PASS | test_data/TD-TC-009668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-009676 |  | PASS | test_data/TD-TC-009676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009556 |  | PASS | test_data/TD-TC-009556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009557 |  | PASS | test_data/TD-TC-009557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009558 |  | PASS | test_data/TD-TC-009558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009559 |  | PASS | test_data/TD-TC-009559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009560 |  | PASS | step 1: test_data/TD-TC-009560.step1.auth-only.json; step 2: test_data/TD-TC-009560.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009561 |  | PASS | step 1: test_data/TD-TC-009561.step1.auth-only.json; step 2: test_data/TD-TC-009561.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009562 |  | PASS | step 1: test_data/TD-TC-009562.step1.auth-only.json; step 2: test_data/TD-TC-009562.step2.completion.json; step 3: test_data/TD-TC-009562.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009563 |  | PASS | step 1: test_data/TD-TC-009563.step1.auth-only.json; step 2: test_data/TD-TC-009563.step2.completion.json; step 3: test_data/TD-TC-009563.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009564 |  | PASS | step 1: test_data/TD-TC-009564.step1.auth-only.json; step 2: test_data/TD-TC-009564.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009565 |  | PASS | step 1: test_data/TD-TC-009565.step1.auth-only.json; step 2: test_data/TD-TC-009565.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009566 |  | PASS | step 1: test_data/TD-TC-009566.step1.auth-only.json; step 2: test_data/TD-TC-009566.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009567 |  | PASS | step 1: test_data/TD-TC-009567.step1.auth-only.json; step 2: test_data/TD-TC-009567.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009568 |  | PASS | step 1: test_data/TD-TC-009568.step1.auth-only.json; step 2: test_data/TD-TC-009568.step2.cancellation.json; step 3: test_data/TD-TC-009568.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009569 |  | PASS | step 1: test_data/TD-TC-009569.step1.auth-only.json; step 2: test_data/TD-TC-009569.step2.cancellation.json; step 3: test_data/TD-TC-009569.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009570 |  | PASS | step 1: test_data/TD-TC-009570.step1.auth-only.json; step 2: test_data/TD-TC-009570.step2.completion.json; step 3: test_data/TD-TC-009570.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009571 |  | PASS | step 1: test_data/TD-TC-009571.step1.auth-only.json; step 2: test_data/TD-TC-009571.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009572 |  | PASS | step 1: test_data/TD-TC-009572.step1.auth-only.json; step 2: test_data/TD-TC-009572.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-009573 |  | PASS | test_data/TD-TC-009573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009520 |  | PASS | test_data/TD-TC-009520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009521 |  | PASS | test_data/TD-TC-009521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009522 |  | PASS | test_data/TD-TC-009522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009523 |  | PASS | test_data/TD-TC-009523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009524 |  | PASS | step 1: test_data/TD-TC-009524.step1.auth-only.json; step 2: test_data/TD-TC-009524.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009525 |  | PASS | step 1: test_data/TD-TC-009525.step1.auth-only.json; step 2: test_data/TD-TC-009525.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009526 |  | PASS | step 1: test_data/TD-TC-009526.step1.auth-only.json; step 2: test_data/TD-TC-009526.step2.completion.json; step 3: test_data/TD-TC-009526.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009527 |  | PASS | step 1: test_data/TD-TC-009527.step1.auth-only.json; step 2: test_data/TD-TC-009527.step2.completion.json; step 3: test_data/TD-TC-009527.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009528 |  | PASS | step 1: test_data/TD-TC-009528.step1.auth-only.json; step 2: test_data/TD-TC-009528.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009529 |  | PASS | step 1: test_data/TD-TC-009529.step1.auth-only.json; step 2: test_data/TD-TC-009529.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009530 |  | PASS | step 1: test_data/TD-TC-009530.step1.auth-only.json; step 2: test_data/TD-TC-009530.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009531 |  | PASS | step 1: test_data/TD-TC-009531.step1.auth-only.json; step 2: test_data/TD-TC-009531.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009532 |  | PASS | step 1: test_data/TD-TC-009532.step1.auth-only.json; step 2: test_data/TD-TC-009532.step2.cancellation.json; step 3: test_data/TD-TC-009532.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009533 |  | PASS | step 1: test_data/TD-TC-009533.step1.auth-only.json; step 2: test_data/TD-TC-009533.step2.cancellation.json; step 3: test_data/TD-TC-009533.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009534 |  | PASS | step 1: test_data/TD-TC-009534.step1.auth-only.json; step 2: test_data/TD-TC-009534.step2.completion.json; step 3: test_data/TD-TC-009534.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009535 |  | PASS | step 1: test_data/TD-TC-009535.step1.auth-only.json; step 2: test_data/TD-TC-009535.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-009536 |  | PASS | step 1: test_data/TD-TC-009536.step1.auth-only.json; step 2: test_data/TD-TC-009536.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009653 |  | PASS | test_data/TD-TC-009653.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009654 |  | PASS | test_data/TD-TC-009654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009655 |  | PASS | test_data/TD-TC-009655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009656 |  | PASS | step 1: test_data/TD-TC-009656.step1.balance-inquiry.json; step 2: test_data/TD-TC-009656.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009657 |  | PASS | test_data/TD-TC-009657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-009663 |  | PASS | test_data/TD-TC-009663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-009664 |  | PASS | test_data/TD-TC-009664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-009665 |  | PASS | test_data/TD-TC-009665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-009666 |  | PASS | step 1: test_data/TD-TC-009666.step1.balance-inquiry.json; step 2: test_data/TD-TC-009666.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-009667 |  | PASS | test_data/TD-TC-009667.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009636 |  | PASS | test_data/TD-TC-009636.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009637 |  | PASS | test_data/TD-TC-009637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009638 |  | PASS | test_data/TD-TC-009638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009639 |  | PASS | step 1: test_data/TD-TC-009639.step1.balance-inquiry.json; step 2: test_data/TD-TC-009639.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009640 |  | PASS | test_data/TD-TC-009640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009671 |  | PASS | test_data/TD-TC-009671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-009674 |  | PASS | test_data/TD-TC-009674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-009642 |  | PASS | test_data/TD-TC-009642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-009643 |  | PASS | test_data/TD-TC-009643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-009644 |  | PASS | test_data/TD-TC-009644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-009645 |  | PASS | step 1: test_data/TD-TC-009645.step1.balance-inquiry.json; step 2: test_data/TD-TC-009645.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-009646 |  | PASS | test_data/TD-TC-009646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-009677 |  | PASS | test_data/TD-TC-009677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-009658 |  | PASS | test_data/TD-TC-009658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-009659 |  | PASS | test_data/TD-TC-009659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-009660 |  | PASS | test_data/TD-TC-009660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-009661 |  | PASS | step 1: test_data/TD-TC-009661.step1.balance-inquiry.json; step 2: test_data/TD-TC-009661.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-009662 |  | PASS | test_data/TD-TC-009662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-009648 |  | PASS | test_data/TD-TC-009648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-009649 |  | PASS | test_data/TD-TC-009649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-009650 |  | PASS | test_data/TD-TC-009650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-009651 |  | PASS | step 1: test_data/TD-TC-009651.step1.balance-inquiry.json; step 2: test_data/TD-TC-009651.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009357 |  | PASS | test_data/TD-TC-009357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009358 |  | PASS | test_data/TD-TC-009358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009359 |  | PASS | test_data/TD-TC-009359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009361 |  | PASS | test_data/TD-TC-009361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009362 |  | PASS | test_data/TD-TC-009362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009363 |  | PASS | test_data/TD-TC-009363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009364 |  | PASS | test_data/TD-TC-009364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009365 |  | PASS | test_data/TD-TC-009365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009367 |  | PASS | test_data/TD-TC-009367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009368 |  | PASS | test_data/TD-TC-009368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009375 |  | PASS | test_data/TD-TC-009375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009376 |  | PASS | test_data/TD-TC-009376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009377 |  | PASS | test_data/TD-TC-009377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009378 |  | PASS | test_data/TD-TC-009378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009379 |  | PASS | step 1: test_data/TD-TC-009379.step1.purchase.json; step 2: test_data/TD-TC-009379.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009380 |  | PASS | step 1: test_data/TD-TC-009380.step1.purchase.json; step 2: test_data/TD-TC-009380.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009381 |  | PASS | step 1: test_data/TD-TC-009381.step1.purchase.json; step 2: test_data/TD-TC-009381.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009382 |  | PASS | step 1: test_data/TD-TC-009382.step1.purchase.json; step 2: test_data/TD-TC-009382.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009383 |  | PASS | step 1: test_data/TD-TC-009383.step1.purchase.json; step 2: test_data/TD-TC-009383.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009384 |  | PASS | step 1: test_data/TD-TC-009384.step1.purchase.json; step 2: test_data/TD-TC-009384.step2.timeout-reversal.json; step 3: test_data/TD-TC-009384.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009385 |  | PASS | step 1: test_data/TD-TC-009385.step1.purchase.json; step 2: test_data/TD-TC-009385.step2.timeout-reversal.json; step 3: test_data/TD-TC-009385.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009386 |  | PASS | step 1: test_data/TD-TC-009386.step1.purchase.json; step 2: test_data/TD-TC-009386.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009387 |  | PASS | step 1: test_data/TD-TC-009387.step1.purchase.json; step 2: test_data/TD-TC-009387.step2.timeout-reversal.json; step 3: test_data/TD-TC-009387.step3.timeout-reversal.json; step 4: test_data/TD-TC-009387.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009388 |  | PASS | step 1: test_data/TD-TC-009388.step1.purchase.json; step 2: test_data/TD-TC-009388.step2.reversal.json; step 3: test_data/TD-TC-009388.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009389 |  | PASS | step 1: test_data/TD-TC-009389.step1.purchase.json; step 2: test_data/TD-TC-009389.step2.timeout-reversal.json; step 3: test_data/TD-TC-009389.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009390 |  | PASS | step 1: test_data/TD-TC-009390.step1.purchase.json; step 2: test_data/TD-TC-009390.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009392 |  | PASS | test_data/TD-TC-009392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009393 |  | PASS | test_data/TD-TC-009393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009395 |  | PASS | test_data/TD-TC-009395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009396 |  | PASS | test_data/TD-TC-009396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009437 |  | PASS | test_data/TD-TC-009437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009438 |  | PASS | test_data/TD-TC-009438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009439 |  | PASS | test_data/TD-TC-009439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009441 |  | PASS | test_data/TD-TC-009441.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009442 |  | PASS | test_data/TD-TC-009442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009443 |  | PASS | test_data/TD-TC-009443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009444 |  | PASS | test_data/TD-TC-009444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009445 |  | PASS | test_data/TD-TC-009445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009447 |  | PASS | test_data/TD-TC-009447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009448 |  | PASS | test_data/TD-TC-009448.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009455 |  | PASS | test_data/TD-TC-009455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009456 |  | PASS | test_data/TD-TC-009456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009457 |  | PASS | test_data/TD-TC-009457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009458 |  | PASS | test_data/TD-TC-009458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009459 |  | PASS | test_data/TD-TC-009459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009460 |  | PASS | step 1: test_data/TD-TC-009460.step1.purchase.json; step 2: test_data/TD-TC-009460.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009461 |  | PASS | step 1: test_data/TD-TC-009461.step1.purchase.json; step 2: test_data/TD-TC-009461.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009462 |  | PASS | step 1: test_data/TD-TC-009462.step1.purchase.json; step 2: test_data/TD-TC-009462.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009463 |  | PASS | step 1: test_data/TD-TC-009463.step1.purchase.json; step 2: test_data/TD-TC-009463.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009464 |  | PASS | step 1: test_data/TD-TC-009464.step1.purchase.json; step 2: test_data/TD-TC-009464.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009465 |  | PASS | step 1: test_data/TD-TC-009465.step1.purchase.json; step 2: test_data/TD-TC-009465.step2.timeout-reversal.json; step 3: test_data/TD-TC-009465.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009466 |  | PASS | step 1: test_data/TD-TC-009466.step1.purchase.json; step 2: test_data/TD-TC-009466.step2.timeout-reversal.json; step 3: test_data/TD-TC-009466.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009467 |  | PASS | step 1: test_data/TD-TC-009467.step1.purchase.json; step 2: test_data/TD-TC-009467.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009468 |  | PASS | step 1: test_data/TD-TC-009468.step1.purchase.json; step 2: test_data/TD-TC-009468.step2.timeout-reversal.json; step 3: test_data/TD-TC-009468.step3.timeout-reversal.json; step 4: test_data/TD-TC-009468.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009469 |  | PASS | step 1: test_data/TD-TC-009469.step1.purchase.json; step 2: test_data/TD-TC-009469.step2.reversal.json; step 3: test_data/TD-TC-009469.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009470 |  | PASS | step 1: test_data/TD-TC-009470.step1.purchase.json; step 2: test_data/TD-TC-009470.step2.timeout-reversal.json; step 3: test_data/TD-TC-009470.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009471 |  | PASS | step 1: test_data/TD-TC-009471.step1.purchase.json; step 2: test_data/TD-TC-009471.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009473 |  | PASS | test_data/TD-TC-009473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009474 |  | PASS | test_data/TD-TC-009474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009476 |  | PASS | test_data/TD-TC-009476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009477 |  | PASS | test_data/TD-TC-009477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009218 |  | PASS | test_data/TD-TC-009218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009219 |  | PASS | test_data/TD-TC-009219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009220 |  | PASS | test_data/TD-TC-009220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009222 |  | PASS | test_data/TD-TC-009222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009223 |  | PASS | test_data/TD-TC-009223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009224 |  | PASS | test_data/TD-TC-009224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009225 |  | PASS | test_data/TD-TC-009225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009226 |  | PASS | test_data/TD-TC-009226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009228 |  | PASS | test_data/TD-TC-009228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009229 |  | PASS | test_data/TD-TC-009229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009236 |  | PASS | test_data/TD-TC-009236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009237 |  | PASS | test_data/TD-TC-009237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009238 |  | PASS | test_data/TD-TC-009238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009239 |  | PASS | test_data/TD-TC-009239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009240 |  | PASS | test_data/TD-TC-009240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009242 |  | PASS | test_data/TD-TC-009242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009243 |  | PASS | test_data/TD-TC-009243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009244 |  | PASS | test_data/TD-TC-009244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009245 |  | PASS | step 1: test_data/TD-TC-009245.step1.purchase.json; step 2: test_data/TD-TC-009245.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009246 |  | PASS | step 1: test_data/TD-TC-009246.step1.purchase.json; step 2: test_data/TD-TC-009246.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009247 |  | PASS | step 1: test_data/TD-TC-009247.step1.purchase.json; step 2: test_data/TD-TC-009247.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009248 |  | PASS | step 1: test_data/TD-TC-009248.step1.purchase.json; step 2: test_data/TD-TC-009248.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009249 |  | PASS | step 1: test_data/TD-TC-009249.step1.purchase.json; step 2: test_data/TD-TC-009249.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009250 |  | PASS | step 1: test_data/TD-TC-009250.step1.purchase.json; step 2: test_data/TD-TC-009250.step2.timeout-reversal.json; step 3: test_data/TD-TC-009250.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009251 |  | PASS | step 1: test_data/TD-TC-009251.step1.purchase.json; step 2: test_data/TD-TC-009251.step2.timeout-reversal.json; step 3: test_data/TD-TC-009251.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009252 |  | PASS | step 1: test_data/TD-TC-009252.step1.purchase.json; step 2: test_data/TD-TC-009252.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009253 |  | PASS | step 1: test_data/TD-TC-009253.step1.purchase.json; step 2: test_data/TD-TC-009253.step2.timeout-reversal.json; step 3: test_data/TD-TC-009253.step3.timeout-reversal.json; step 4: test_data/TD-TC-009253.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009254 |  | PASS | step 1: test_data/TD-TC-009254.step1.purchase.json; step 2: test_data/TD-TC-009254.step2.reversal.json; step 3: test_data/TD-TC-009254.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009255 |  | PASS | step 1: test_data/TD-TC-009255.step1.purchase.json; step 2: test_data/TD-TC-009255.step2.timeout-reversal.json; step 3: test_data/TD-TC-009255.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009256 |  | PASS | step 1: test_data/TD-TC-009256.step1.purchase.json; step 2: test_data/TD-TC-009256.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009259 |  | PASS | test_data/TD-TC-009259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009261 |  | PASS | test_data/TD-TC-009261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009262 |  | PASS | test_data/TD-TC-009262.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009263 |  | PASS | test_data/TD-TC-009263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009273 |  | PASS | test_data/TD-TC-009273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009274 |  | PASS | test_data/TD-TC-009274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009275 |  | PASS | test_data/TD-TC-009275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-009675 |  | PASS | test_data/TD-TC-009675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009276 |  | PASS | test_data/TD-TC-009276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009277 |  | PASS | test_data/TD-TC-009277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009278 |  | PASS | test_data/TD-TC-009278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009280 |  | PASS | test_data/TD-TC-009280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009281 |  | PASS | test_data/TD-TC-009281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009282 |  | PASS | test_data/TD-TC-009282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009283 |  | PASS | test_data/TD-TC-009283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009284 |  | PASS | test_data/TD-TC-009284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009286 |  | PASS | test_data/TD-TC-009286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009287 |  | PASS | test_data/TD-TC-009287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009294 |  | PASS | test_data/TD-TC-009294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009295 |  | PASS | test_data/TD-TC-009295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009296 |  | PASS | test_data/TD-TC-009296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009298 |  | PASS | test_data/TD-TC-009298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009299 |  | PASS | step 1: test_data/TD-TC-009299.step1.purchase.json; step 2: test_data/TD-TC-009299.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009300 |  | PASS | step 1: test_data/TD-TC-009300.step1.purchase.json; step 2: test_data/TD-TC-009300.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009301 |  | PASS | step 1: test_data/TD-TC-009301.step1.purchase.json; step 2: test_data/TD-TC-009301.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009302 |  | PASS | step 1: test_data/TD-TC-009302.step1.purchase.json; step 2: test_data/TD-TC-009302.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009303 |  | PASS | step 1: test_data/TD-TC-009303.step1.purchase.json; step 2: test_data/TD-TC-009303.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009304 |  | PASS | step 1: test_data/TD-TC-009304.step1.purchase.json; step 2: test_data/TD-TC-009304.step2.timeout-reversal.json; step 3: test_data/TD-TC-009304.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009305 |  | PASS | step 1: test_data/TD-TC-009305.step1.purchase.json; step 2: test_data/TD-TC-009305.step2.timeout-reversal.json; step 3: test_data/TD-TC-009305.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009306 |  | PASS | step 1: test_data/TD-TC-009306.step1.purchase.json; step 2: test_data/TD-TC-009306.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009307 |  | PASS | step 1: test_data/TD-TC-009307.step1.purchase.json; step 2: test_data/TD-TC-009307.step2.timeout-reversal.json; step 3: test_data/TD-TC-009307.step3.timeout-reversal.json; step 4: test_data/TD-TC-009307.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009308 |  | PASS | step 1: test_data/TD-TC-009308.step1.purchase.json; step 2: test_data/TD-TC-009308.step2.reversal.json; step 3: test_data/TD-TC-009308.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009309 |  | PASS | step 1: test_data/TD-TC-009309.step1.purchase.json; step 2: test_data/TD-TC-009309.step2.timeout-reversal.json; step 3: test_data/TD-TC-009309.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009310 |  | PASS | step 1: test_data/TD-TC-009310.step1.purchase.json; step 2: test_data/TD-TC-009310.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009313 |  | PASS | test_data/TD-TC-009313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009315 |  | PASS | test_data/TD-TC-009315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-009316 |  | PASS | test_data/TD-TC-009316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009397 |  | PASS | test_data/TD-TC-009397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009398 |  | PASS | test_data/TD-TC-009398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009399 |  | PASS | test_data/TD-TC-009399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009401 |  | PASS | test_data/TD-TC-009401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009402 |  | PASS | test_data/TD-TC-009402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009403 |  | PASS | test_data/TD-TC-009403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009404 |  | PASS | test_data/TD-TC-009404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009405 |  | PASS | test_data/TD-TC-009405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009407 |  | PASS | test_data/TD-TC-009407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009408 |  | PASS | test_data/TD-TC-009408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009415 |  | PASS | test_data/TD-TC-009415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009416 |  | PASS | test_data/TD-TC-009416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009417 |  | PASS | test_data/TD-TC-009417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009418 |  | PASS | test_data/TD-TC-009418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009419 |  | PASS | step 1: test_data/TD-TC-009419.step1.purchase.json; step 2: test_data/TD-TC-009419.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009420 |  | PASS | step 1: test_data/TD-TC-009420.step1.purchase.json; step 2: test_data/TD-TC-009420.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009421 |  | PASS | step 1: test_data/TD-TC-009421.step1.purchase.json; step 2: test_data/TD-TC-009421.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009422 |  | PASS | step 1: test_data/TD-TC-009422.step1.purchase.json; step 2: test_data/TD-TC-009422.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009423 |  | PASS | step 1: test_data/TD-TC-009423.step1.purchase.json; step 2: test_data/TD-TC-009423.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009424 |  | PASS | step 1: test_data/TD-TC-009424.step1.purchase.json; step 2: test_data/TD-TC-009424.step2.timeout-reversal.json; step 3: test_data/TD-TC-009424.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009425 |  | PASS | step 1: test_data/TD-TC-009425.step1.purchase.json; step 2: test_data/TD-TC-009425.step2.timeout-reversal.json; step 3: test_data/TD-TC-009425.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009426 |  | PASS | step 1: test_data/TD-TC-009426.step1.purchase.json; step 2: test_data/TD-TC-009426.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009427 |  | PASS | step 1: test_data/TD-TC-009427.step1.purchase.json; step 2: test_data/TD-TC-009427.step2.timeout-reversal.json; step 3: test_data/TD-TC-009427.step3.timeout-reversal.json; step 4: test_data/TD-TC-009427.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009428 |  | PASS | step 1: test_data/TD-TC-009428.step1.purchase.json; step 2: test_data/TD-TC-009428.step2.reversal.json; step 3: test_data/TD-TC-009428.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009429 |  | PASS | step 1: test_data/TD-TC-009429.step1.purchase.json; step 2: test_data/TD-TC-009429.step2.timeout-reversal.json; step 3: test_data/TD-TC-009429.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009430 |  | PASS | step 1: test_data/TD-TC-009430.step1.purchase.json; step 2: test_data/TD-TC-009430.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009432 |  | PASS | test_data/TD-TC-009432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009433 |  | PASS | test_data/TD-TC-009433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009435 |  | PASS | test_data/TD-TC-009435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-009436 |  | PASS | test_data/TD-TC-009436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009317 |  | PASS | test_data/TD-TC-009317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009318 |  | PASS | test_data/TD-TC-009318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009319 |  | PASS | test_data/TD-TC-009319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009321 |  | PASS | test_data/TD-TC-009321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009322 |  | PASS | test_data/TD-TC-009322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009323 |  | PASS | test_data/TD-TC-009323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009324 |  | PASS | test_data/TD-TC-009324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009325 |  | PASS | test_data/TD-TC-009325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009327 |  | PASS | test_data/TD-TC-009327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009328 |  | PASS | test_data/TD-TC-009328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009335 |  | PASS | test_data/TD-TC-009335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009336 |  | PASS | test_data/TD-TC-009336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009337 |  | PASS | test_data/TD-TC-009337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009338 |  | PASS | test_data/TD-TC-009338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009339 |  | PASS | step 1: test_data/TD-TC-009339.step1.purchase.json; step 2: test_data/TD-TC-009339.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009340 |  | PASS | step 1: test_data/TD-TC-009340.step1.purchase.json; step 2: test_data/TD-TC-009340.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009341 |  | PASS | step 1: test_data/TD-TC-009341.step1.purchase.json; step 2: test_data/TD-TC-009341.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009342 |  | PASS | step 1: test_data/TD-TC-009342.step1.purchase.json; step 2: test_data/TD-TC-009342.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009343 |  | PASS | step 1: test_data/TD-TC-009343.step1.purchase.json; step 2: test_data/TD-TC-009343.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009344 |  | PASS | step 1: test_data/TD-TC-009344.step1.purchase.json; step 2: test_data/TD-TC-009344.step2.timeout-reversal.json; step 3: test_data/TD-TC-009344.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009345 |  | PASS | step 1: test_data/TD-TC-009345.step1.purchase.json; step 2: test_data/TD-TC-009345.step2.timeout-reversal.json; step 3: test_data/TD-TC-009345.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009346 |  | PASS | step 1: test_data/TD-TC-009346.step1.purchase.json; step 2: test_data/TD-TC-009346.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009347 |  | PASS | step 1: test_data/TD-TC-009347.step1.purchase.json; step 2: test_data/TD-TC-009347.step2.timeout-reversal.json; step 3: test_data/TD-TC-009347.step3.timeout-reversal.json; step 4: test_data/TD-TC-009347.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009348 |  | PASS | step 1: test_data/TD-TC-009348.step1.purchase.json; step 2: test_data/TD-TC-009348.step2.reversal.json; step 3: test_data/TD-TC-009348.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009349 |  | PASS | step 1: test_data/TD-TC-009349.step1.purchase.json; step 2: test_data/TD-TC-009349.step2.timeout-reversal.json; step 3: test_data/TD-TC-009349.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009350 |  | PASS | step 1: test_data/TD-TC-009350.step1.purchase.json; step 2: test_data/TD-TC-009350.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009353 |  | PASS | test_data/TD-TC-009353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009355 |  | PASS | test_data/TD-TC-009355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009356 |  | PASS | test_data/TD-TC-009356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009669 |  | PASS | test_data/TD-TC-009669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009615 |  | PASS | test_data/TD-TC-009615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009616 |  | PASS | test_data/TD-TC-009616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009617 |  | PASS | test_data/TD-TC-009617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009618 |  | PASS | step 1: test_data/TD-TC-009618.step1.return.json; step 2: test_data/TD-TC-009618.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009619 |  | PASS | step 1: test_data/TD-TC-009619.step1.return.json; step 2: test_data/TD-TC-009619.step2.void-return.json; step 3: test_data/TD-TC-009619.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009620 |  | PASS | step 1: test_data/TD-TC-009620.step1.return.json; step 2: test_data/TD-TC-009620.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009621 |  | PASS | test_data/TD-TC-009621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009629 |  | PASS | test_data/TD-TC-009629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009630 |  | PASS | test_data/TD-TC-009630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009631 |  | PASS | test_data/TD-TC-009631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009632 |  | PASS | step 1: test_data/TD-TC-009632.step1.return.json; step 2: test_data/TD-TC-009632.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009633 |  | PASS | step 1: test_data/TD-TC-009633.step1.return.json; step 2: test_data/TD-TC-009633.step2.void-return.json; step 3: test_data/TD-TC-009633.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009634 |  | PASS | step 1: test_data/TD-TC-009634.step1.return.json; step 2: test_data/TD-TC-009634.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-009635 |  | PASS | test_data/TD-TC-009635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009592 |  | PASS | test_data/TD-TC-009592.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009593 |  | PASS | test_data/TD-TC-009593.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009594 |  | PASS | test_data/TD-TC-009594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009595 |  | PASS | step 1: test_data/TD-TC-009595.step1.return.json; step 2: test_data/TD-TC-009595.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009596 |  | PASS | step 1: test_data/TD-TC-009596.step1.return.json; step 2: test_data/TD-TC-009596.step2.void-return.json; step 3: test_data/TD-TC-009596.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009597 |  | PASS | step 1: test_data/TD-TC-009597.step1.return.json; step 2: test_data/TD-TC-009597.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009598 |  | PASS | test_data/TD-TC-009598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-009672 |  | PASS | test_data/TD-TC-009672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009600 |  | PASS | test_data/TD-TC-009600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009601 |  | PASS | test_data/TD-TC-009601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009602 |  | PASS | test_data/TD-TC-009602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009603 |  | PASS | step 1: test_data/TD-TC-009603.step1.return.json; step 2: test_data/TD-TC-009603.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009604 |  | PASS | step 1: test_data/TD-TC-009604.step1.return.json; step 2: test_data/TD-TC-009604.step2.void-return.json; step 3: test_data/TD-TC-009604.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009605 |  | PASS | step 1: test_data/TD-TC-009605.step1.return.json; step 2: test_data/TD-TC-009605.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009606 |  | PASS | test_data/TD-TC-009606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-009673 |  | PASS | test_data/TD-TC-009673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009622 |  | PASS | test_data/TD-TC-009622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009623 |  | PASS | test_data/TD-TC-009623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009624 |  | PASS | test_data/TD-TC-009624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009625 |  | PASS | step 1: test_data/TD-TC-009625.step1.return.json; step 2: test_data/TD-TC-009625.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009626 |  | PASS | step 1: test_data/TD-TC-009626.step1.return.json; step 2: test_data/TD-TC-009626.step2.void-return.json; step 3: test_data/TD-TC-009626.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009627 |  | PASS | step 1: test_data/TD-TC-009627.step1.return.json; step 2: test_data/TD-TC-009627.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-009628 |  | PASS | test_data/TD-TC-009628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009608 |  | PASS | test_data/TD-TC-009608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009609 |  | PASS | test_data/TD-TC-009609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009610 |  | PASS | test_data/TD-TC-009610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009611 |  | PASS | step 1: test_data/TD-TC-009611.step1.return.json; step 2: test_data/TD-TC-009611.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009612 |  | PASS | step 1: test_data/TD-TC-009612.step1.return.json; step 2: test_data/TD-TC-009612.step2.void-return.json; step 3: test_data/TD-TC-009612.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-009613 |  | PASS | step 1: test_data/TD-TC-009613.step1.return.json; step 2: test_data/TD-TC-009613.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-BAF2474B | BUYPASS ATL105 NYCE Debit | TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-BAF2474B — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 NYCE Debit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009538** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009538.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009539** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009539.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009540** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009540.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009541** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009541.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009542** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009542.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009542.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009542.step2.cancellation.json`
  - **TC-009543** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009543.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009543.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009543.step2.completion.json`
  - **TC-009544** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009544.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009544.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009544.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-009544.step3.reversal.json`
  - **TC-009545** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009545.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009545.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009545.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009545.step3.timeout-reversal.json`
  - **TC-009546** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009546.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009546.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009546.step2.completion.json`
  - **TC-009547** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009547.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009547.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009547.step2.completion.json`
  - **TC-009548** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009548.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009548.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009548.step2.cancellation.json`
  - **TC-009549** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009549.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009549.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-009549.step2.split-tender.json`
  - **TC-009550** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009550.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009550.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009550.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-009550.step3.cancellation.json`
  - **TC-009551** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009551.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009551.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009551.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009551.step3.totals.json`
  - **TC-009552** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009552.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009552.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009552.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009552.step3.totals.json`
  - **TC-009553** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009553.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009553.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009553.step2.totals.json`
  - **TC-009554** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009554.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009554.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009554.step2.completion.json`
  - **TC-009555** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe — TC-009555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009555.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009574** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009574.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009575** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009575.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009576** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009576.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009577** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009577.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009578** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009578.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009578.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009578.step2.cancellation.json`
  - **TC-009579** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009579.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009579.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009579.step2.completion.json`
  - **TC-009580** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009580.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009580.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009580.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-009580.step3.reversal.json`
  - **TC-009581** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009581.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009581.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009581.step3.timeout-reversal.json`
  - **TC-009582** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009582.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009582.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009582.step2.completion.json`
  - **TC-009583** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009583.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009583.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009583.step2.completion.json`
  - **TC-009584** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009584.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009584.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009584.step2.cancellation.json`
  - **TC-009585** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009585.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009585.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-009585.step2.split-tender.json`
  - **TC-009586** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009586.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009586.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009586.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-009586.step3.cancellation.json`
  - **TC-009587** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009587.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009587.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009587.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009587.step3.totals.json`
  - **TC-009588** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009588.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009588.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009588.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009588.step3.totals.json`
  - **TC-009589** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009589.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009589.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009589.step2.totals.json`
  - **TC-009590** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009590.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009590.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009590.step2.completion.json`
  - **TC-009591** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device — TC-009591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009591.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009478** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009478.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009479** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009479.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009480** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009480.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009481** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009481.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009482** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009482.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009482.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009482.step2.cancellation.json`
  - **TC-009483** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009483.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009483.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009483.step2.completion.json`
  - **TC-009484** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009484.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009484.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009484.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-009484.step3.reversal.json`
  - **TC-009485** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009485.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009485.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009485.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009485.step3.timeout-reversal.json`
  - **TC-009486** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009486.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009486.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009486.step2.completion.json`
  - **TC-009487** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009487.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009487.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009487.step2.completion.json`
  - **TC-009488** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009488.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009488.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009488.step2.cancellation.json`
  - **TC-009489** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009489.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009489.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-009489.step2.split-tender.json`
  - **TC-009490** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009490.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009490.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009490.step2.completion.json`
  - **TC-009491** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009491.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009491.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009491.step2.completion.json`
  - **TC-009492** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009492.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009492.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009492.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-009492.step3.cancellation.json`
  - **TC-009493** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009493.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009493.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009493.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009493.step3.totals.json`
  - **TC-009494** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009494.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009494.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009494.step3.totals.json`
  - **TC-009495** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009495.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009495.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009495.step2.totals.json`
  - **TC-009496** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009496.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009497** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009497.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009497.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009497.step2.completion.json`
  - **TC-009678** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip — TC-009678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009678.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009499** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009499.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009500** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009500.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009501** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009501.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009502** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009502.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009503** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009503.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009503.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009503.step2.cancellation.json`
  - **TC-009504** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009504.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009504.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009504.step2.completion.json`
  - **TC-009505** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009505.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009505.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009505.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-009505.step3.reversal.json`
  - **TC-009506** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009506.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009506.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009506.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009506.step3.timeout-reversal.json`
  - **TC-009507** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009507.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009507.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009507.step2.completion.json`
  - **TC-009508** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009508.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009508.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009508.step2.completion.json`
  - **TC-009509** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009509.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009509.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009509.step2.cancellation.json`
  - **TC-009510** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009510.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009510.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-009510.step2.split-tender.json`
  - **TC-009511** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009511.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009511.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009511.step2.completion.json`
  - **TC-009512** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009512.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009512.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009512.step2.completion.json`
  - **TC-009513** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009513.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009513.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009513.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-009513.step3.cancellation.json`
  - **TC-009514** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009514.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009514.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009514.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009514.step3.totals.json`
  - **TC-009515** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009515.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009515.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009515.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009515.step3.totals.json`
  - **TC-009516** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009516.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009516.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009516.step2.totals.json`
  - **TC-009517** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009517.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009518** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009518.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009518.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009518.step2.completion.json`
  - **TC-009668** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009668.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-009676** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip — TC-009676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009676.json` — 4 segments, 34 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009556** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009556.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009557** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009557.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009558** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009558.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009559** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009559.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009560** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009560.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009560.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009560.step2.cancellation.json`
  - **TC-009561** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009561.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009561.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009561.step2.completion.json`
  - **TC-009562** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009562.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009562.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009562.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-009562.step3.reversal.json`
  - **TC-009563** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009563.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009563.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009563.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009563.step3.timeout-reversal.json`
  - **TC-009564** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009564.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009564.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009564.step2.completion.json`
  - **TC-009565** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009565.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009565.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009565.step2.completion.json`
  - **TC-009566** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009566.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009566.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009566.step2.cancellation.json`
  - **TC-009567** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009567.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009567.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-009567.step2.split-tender.json`
  - **TC-009568** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009568.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009568.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009568.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-009568.step3.cancellation.json`
  - **TC-009569** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009569.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009569.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009569.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009569.step3.totals.json`
  - **TC-009570** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009570.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009570.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009570.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009570.step3.totals.json`
  - **TC-009571** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009571.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009571.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009571.step2.totals.json`
  - **TC-009572** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009572.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009572.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009572.step2.completion.json`
  - **TC-009573** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback — TC-009573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009573.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009520** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009520.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009521** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009521.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009522** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009522.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009523** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009523.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009524** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009524.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009524.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009524.step2.cancellation.json`
  - **TC-009525** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009525.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009525.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009525.step2.completion.json`
  - **TC-009526** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009526.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009526.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009526.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-009526.step3.reversal.json`
  - **TC-009527** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009527.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009527.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009527.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009527.step3.timeout-reversal.json`
  - **TC-009528** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009528.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009528.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009528.step2.completion.json`
  - **TC-009529** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009529.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009529.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009529.step2.completion.json`
  - **TC-009530** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009530.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009530.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009530.step2.cancellation.json`
  - **TC-009531** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009531.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009531.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-009531.step2.split-tender.json`
  - **TC-009532** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009532.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009532.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009532.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-009532.step3.cancellation.json`
  - **TC-009533** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009533.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009533.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-009533.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009533.step3.totals.json`
  - **TC-009534** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009534.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009534.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009534.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009534.step3.totals.json`
  - **TC-009535** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009535.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009535.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009535.step2.totals.json`
  - **TC-009536** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe — TC-009536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009536.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-009536.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-009536.step2.completion.json`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009653** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-009653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009653.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009654** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-009654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009654.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009655** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-009655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009655.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009656** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-009656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009656.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-009656.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009656.step2.totals.json`
  - **TC-009657** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe — TC-009657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009657.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009663** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-009663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009663.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009664** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-009664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009664.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009665** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-009665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009665.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009666** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-009666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009666.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-009666.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009666.step2.totals.json`
  - **TC-009667** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-009667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009667.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009636** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009636.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009637** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009637.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009638** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009638.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009639** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009639.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-009639.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009639.step2.totals.json`
  - **TC-009640** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009640.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009671** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009671.json` — 4 segments, 31 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009674** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip — TC-009674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009674.json` — 4 segments, 32 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009642** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip — TC-009642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009642.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009643** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip — TC-009643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009643.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009644** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip — TC-009644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009644.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009645** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip — TC-009645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009645.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-009645.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009645.step2.totals.json`
  - **TC-009646** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip — TC-009646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009646.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009677** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip — TC-009677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009677.json` — 4 segments, 33 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009658** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback — TC-009658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009658.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009659** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback — TC-009659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009659.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009660** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback — TC-009660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009660.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009661** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback — TC-009661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009661.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-009661.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009661.step2.totals.json`
  - **TC-009662** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback — TC-009662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009662.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009648** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe — TC-009648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009648.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009649** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe — TC-009649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009649.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009650** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe — TC-009650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009650.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-009651** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe — TC-009651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009651.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-009651.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009651.step2.totals.json`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009357** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009357.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009358** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009358.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009359** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009359.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009361** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009361.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009362** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009362.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009363** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009363.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009364** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009364.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009365** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009365.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009367** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009367.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009368** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009368.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009375** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009375.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009376** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009376.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009377** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009378** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009378.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009379** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009379.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009379.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009379.step2.reversal.json`
  - **TC-009380** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009380.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009380.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009380.step2.timeout-reversal.json`
  - **TC-009381** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009381.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009381.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009381.step2.void.json`
  - **TC-009382** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009382.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009382.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009382.step2.timeout-reversal.json`
  - **TC-009383** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009383.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009383.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009383.step2.split-tender.json`
  - **TC-009384** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009384.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009384.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009384.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009384.step3.timeout-reversal.json`
  - **TC-009385** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009385.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009385.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009385.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-009385.step3.purchase.json`
  - **TC-009386** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009386.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009386.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009386.step2.timeout-reversal.json`
  - **TC-009387** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009387.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009387.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009387.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009387.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009387.step4.timeout-reversal.json`
  - **TC-009388** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009388.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009388.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009388.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009388.step3.totals.json`
  - **TC-009389** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009389.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009389.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009389.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009389.step3.totals.json`
  - **TC-009390** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009390.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009390.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009390.step2.totals.json`
  - **TC-009392** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009392.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009393** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009393.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009395** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009395.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009396** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe — TC-009396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009396.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009437** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009437.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009438** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009438.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009439** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009439.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009441** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009441.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009442** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009442.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009443** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009443.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009444** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009444.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009445** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009445.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009447** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009447.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009448** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009448.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009455** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009455.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009456** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009456.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009457** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009457.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009458** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009458.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009459** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009459.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009460** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009460.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009460.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009460.step2.reversal.json`
  - **TC-009461** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009461.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009461.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009461.step2.timeout-reversal.json`
  - **TC-009462** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009462.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009462.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009462.step2.void.json`
  - **TC-009463** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009463.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009463.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009463.step2.timeout-reversal.json`
  - **TC-009464** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009464.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009464.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009464.step2.split-tender.json`
  - **TC-009465** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009465.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009465.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009465.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009465.step3.timeout-reversal.json`
  - **TC-009466** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009466.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009466.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009466.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-009466.step3.purchase.json`
  - **TC-009467** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009467.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009467.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009467.step2.timeout-reversal.json`
  - **TC-009468** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009468.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009468.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009468.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009468.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009468.step4.timeout-reversal.json`
  - **TC-009469** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009469.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009469.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009469.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009469.step3.totals.json`
  - **TC-009470** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009470.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009470.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009470.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009470.step3.totals.json`
  - **TC-009471** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009471.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009471.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009471.step2.totals.json`
  - **TC-009473** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009473.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009474** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009474.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009476** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009476.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009477** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-009477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009477.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009218** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009218.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009219** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009219.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009220** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009220.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009222** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009222.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009223** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009223.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009224** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009224.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009225** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009225.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009226** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009226.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009228** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009228.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009229** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009229.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009236** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009236.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009237** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009237.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009238** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009238.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009239** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009239.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009240** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009240.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009242** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009242.json` — 4 segments, 42 elements (17 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009243** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009243.json` — 4 segments, 39 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009244** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009244.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009245** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009245.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009245.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009245.step2.reversal.json`
  - **TC-009246** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009246.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009246.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009246.step2.timeout-reversal.json`
  - **TC-009247** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009247.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009247.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009247.step2.void.json`
  - **TC-009248** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009248.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009248.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009248.step2.timeout-reversal.json`
  - **TC-009249** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009249.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009249.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009249.step2.split-tender.json`
  - **TC-009250** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009250.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009250.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009250.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009250.step3.timeout-reversal.json`
  - **TC-009251** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009251.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009251.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009251.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-009251.step3.purchase.json`
  - **TC-009252** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009252.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009252.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009252.step2.timeout-reversal.json`
  - **TC-009253** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009253.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009253.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009253.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009253.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009253.step4.timeout-reversal.json`
  - **TC-009254** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009254.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009254.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009254.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009254.step3.totals.json`
  - **TC-009255** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009255.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009255.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009255.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009255.step3.totals.json`
  - **TC-009256** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009256.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009256.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009256.step2.totals.json`
  - **TC-009259** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009259.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009261** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009261.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009262** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009262.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009263** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009263.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009273** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009273.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009274** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009274.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009275** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009275.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009675** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip — TC-009675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009675.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009276** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009276.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009277** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009277.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009278** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009278.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009280** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009280.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009281** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009281.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009282** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009282.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009283** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009283.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009284** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009284.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009286** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009286.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009287** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009287.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009294** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009294.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009295** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009295.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009296** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009296.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009298** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009298.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009299** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009299.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009299.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009299.step2.reversal.json`
  - **TC-009300** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009300.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009300.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009300.step2.timeout-reversal.json`
  - **TC-009301** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009301.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009301.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009301.step2.void.json`
  - **TC-009302** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009302.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009302.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009302.step2.timeout-reversal.json`
  - **TC-009303** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009303.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009303.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009303.step2.split-tender.json`
  - **TC-009304** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009304.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009304.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009304.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009304.step3.timeout-reversal.json`
  - **TC-009305** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009305.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009305.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009305.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-009305.step3.purchase.json`
  - **TC-009306** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009306.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009306.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009306.step2.timeout-reversal.json`
  - **TC-009307** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009307.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009307.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009307.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009307.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009307.step4.timeout-reversal.json`
  - **TC-009308** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009308.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009308.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009308.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009308.step3.totals.json`
  - **TC-009309** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009309.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009309.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009309.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009309.step3.totals.json`
  - **TC-009310** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009310.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009310.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009310.step2.totals.json`
  - **TC-009313** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009313.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009315** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009315.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009316** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip — TC-009316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009316.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009397** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009397.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009398** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009398.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009399** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009399.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009401** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009401.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009402** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009402.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009403** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009403.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009404** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009404.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009405** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009405.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009407** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009407.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009408** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009408.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009415** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009415.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009416** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009416.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009417** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009417.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009418** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009418.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009419** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009419.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009419.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009419.step2.reversal.json`
  - **TC-009420** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009420.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009420.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009420.step2.timeout-reversal.json`
  - **TC-009421** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009421.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009421.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009421.step2.void.json`
  - **TC-009422** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009422.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009422.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009422.step2.timeout-reversal.json`
  - **TC-009423** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009423.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009423.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009423.step2.split-tender.json`
  - **TC-009424** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009424.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009424.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009424.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009424.step3.timeout-reversal.json`
  - **TC-009425** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009425.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009425.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009425.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-009425.step3.purchase.json`
  - **TC-009426** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009426.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009426.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009426.step2.timeout-reversal.json`
  - **TC-009427** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009427.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009427.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009427.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009427.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009427.step4.timeout-reversal.json`
  - **TC-009428** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009428.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009428.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009428.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009428.step3.totals.json`
  - **TC-009429** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009429.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009429.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009429.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009429.step3.totals.json`
  - **TC-009430** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009430.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009430.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009430.step2.totals.json`
  - **TC-009432** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009432.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009433** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009433.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009435** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009435.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009436** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback — TC-009436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009436.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009317** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009317.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009318** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009318.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009319** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009319.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009321** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009321.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009322** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009322.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009323** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009323.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009324** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009324.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009325** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009325.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009327** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009327.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009328** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009328.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009335** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009335.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009336** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009336.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009337** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009337.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009338** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009338.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009339** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009339.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009339.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009339.step2.reversal.json`
  - **TC-009340** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009340.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009340.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009340.step2.timeout-reversal.json`
  - **TC-009341** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009341.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009341.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009341.step2.void.json`
  - **TC-009342** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009342.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009342.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009342.step2.timeout-reversal.json`
  - **TC-009343** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009343.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009343.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009343.step2.split-tender.json`
  - **TC-009344** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009344.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009344.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009344.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009344.step3.timeout-reversal.json`
  - **TC-009345** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009345.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009345.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009345.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-009345.step3.purchase.json`
  - **TC-009346** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009346.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009346.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009346.step2.timeout-reversal.json`
  - **TC-009347** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009347.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009347.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009347.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009347.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009347.step4.timeout-reversal.json`
  - **TC-009348** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009348.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009348.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009348.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009348.step3.totals.json`
  - **TC-009349** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009349.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009349.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-009349.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009349.step3.totals.json`
  - **TC-009350** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009350.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009350.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009350.step2.totals.json`
  - **TC-009353** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009353.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009355** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009355.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009356** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009356.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009669** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe — TC-009669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009669.json` — 3 segments, 20 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 141` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009615** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009615.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009616** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009616.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009617** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009617.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009618** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009618.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009618.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009618.step2.void-return.json`
  - **TC-009619** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009619.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009619.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009619.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009619.step3.totals.json`
  - **TC-009620** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009620.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009620.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009620.step2.totals.json`
  - **TC-009621** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe — TC-009621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009629** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009629.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009630** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009630.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009631** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009631.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009632** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009632.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009632.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009632.step2.void-return.json`
  - **TC-009633** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009633.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009633.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009633.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009633.step3.totals.json`
  - **TC-009634** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009634.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009634.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009634.step2.totals.json`
  - **TC-009635** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device — TC-009635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009635.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009592** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009592.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009593** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009593.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009594** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009594.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009595** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009595.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009595.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009595.step2.void-return.json`
  - **TC-009596** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009596.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009596.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009596.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009596.step3.totals.json`
  - **TC-009597** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009597.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009597.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009597.step2.totals.json`
  - **TC-009598** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009598.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009672** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip — TC-009672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009672.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009600** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009600.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009601** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009601.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009602** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009602.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009603** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009603.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009603.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009603.step2.void-return.json`
  - **TC-009604** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009604.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009604.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009604.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009604.step3.totals.json`
  - **TC-009605** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009605.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009605.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009605.step2.totals.json`
  - **TC-009606** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009606.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009673** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip — TC-009673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009673.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009622** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009622.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009623** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009623.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009624** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009624.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009625** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009625.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009625.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009625.step2.void-return.json`
  - **TC-009626** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009626.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009626.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009626.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009626.step3.totals.json`
  - **TC-009627** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009627.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009627.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009627.step2.totals.json`
  - **TC-009628** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback — TC-009628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009628.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009608** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe — TC-009608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009608.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009609** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe — TC-009609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009610** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe — TC-009610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009610.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009611** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe — TC-009611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009611.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009611.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009611.step2.void-return.json`
  - **TC-009612** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe — TC-009612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009612.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009612.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-009612.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009612.step3.totals.json`
  - **TC-009613** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe — TC-009613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009613.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-009613.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009613.step2.totals.json`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-NYCE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
