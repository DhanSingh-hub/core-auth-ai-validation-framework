# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-8034f05508` · Filter `full-atl105` · Selection `{"network": ["SHAZAM"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:48:34.724748+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:48:41.692957+00:00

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
| Total scenarios / test cases | 174 / 370 |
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
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018611 |  | PASS | test_data/TD-TC-018611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018612 |  | PASS | test_data/TD-TC-018612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018613 |  | PASS | test_data/TD-TC-018613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018614 |  | PASS | test_data/TD-TC-018614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018615 |  | PASS | step 1: test_data/TD-TC-018615.step1.auth-only.json; step 2: test_data/TD-TC-018615.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018616 |  | PASS | step 1: test_data/TD-TC-018616.step1.auth-only.json; step 2: test_data/TD-TC-018616.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018617 |  | PASS | step 1: test_data/TD-TC-018617.step1.auth-only.json; step 2: test_data/TD-TC-018617.step2.completion.json; step 3: test_data/TD-TC-018617.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018618 |  | PASS | step 1: test_data/TD-TC-018618.step1.auth-only.json; step 2: test_data/TD-TC-018618.step2.completion.json; step 3: test_data/TD-TC-018618.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018619 |  | PASS | step 1: test_data/TD-TC-018619.step1.auth-only.json; step 2: test_data/TD-TC-018619.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018620 |  | PASS | step 1: test_data/TD-TC-018620.step1.auth-only.json; step 2: test_data/TD-TC-018620.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018621 |  | PASS | step 1: test_data/TD-TC-018621.step1.auth-only.json; step 2: test_data/TD-TC-018621.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018622 |  | PASS | step 1: test_data/TD-TC-018622.step1.auth-only.json; step 2: test_data/TD-TC-018622.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018623 |  | PASS | step 1: test_data/TD-TC-018623.step1.auth-only.json; step 2: test_data/TD-TC-018623.step2.cancellation.json; step 3: test_data/TD-TC-018623.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018624 |  | PASS | step 1: test_data/TD-TC-018624.step1.auth-only.json; step 2: test_data/TD-TC-018624.step2.cancellation.json; step 3: test_data/TD-TC-018624.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018625 |  | PASS | step 1: test_data/TD-TC-018625.step1.auth-only.json; step 2: test_data/TD-TC-018625.step2.completion.json; step 3: test_data/TD-TC-018625.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018626 |  | PASS | step 1: test_data/TD-TC-018626.step1.auth-only.json; step 2: test_data/TD-TC-018626.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018627 |  | PASS | step 1: test_data/TD-TC-018627.step1.auth-only.json; step 2: test_data/TD-TC-018627.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018628 |  | PASS | test_data/TD-TC-018628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018647 |  | PASS | test_data/TD-TC-018647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018648 |  | PASS | test_data/TD-TC-018648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018649 |  | PASS | test_data/TD-TC-018649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018650 |  | PASS | test_data/TD-TC-018650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018651 |  | PASS | step 1: test_data/TD-TC-018651.step1.auth-only.json; step 2: test_data/TD-TC-018651.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018652 |  | PASS | step 1: test_data/TD-TC-018652.step1.auth-only.json; step 2: test_data/TD-TC-018652.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018653 |  | PASS | step 1: test_data/TD-TC-018653.step1.auth-only.json; step 2: test_data/TD-TC-018653.step2.completion.json; step 3: test_data/TD-TC-018653.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018654 |  | PASS | step 1: test_data/TD-TC-018654.step1.auth-only.json; step 2: test_data/TD-TC-018654.step2.completion.json; step 3: test_data/TD-TC-018654.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018655 |  | PASS | step 1: test_data/TD-TC-018655.step1.auth-only.json; step 2: test_data/TD-TC-018655.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018656 |  | PASS | step 1: test_data/TD-TC-018656.step1.auth-only.json; step 2: test_data/TD-TC-018656.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018657 |  | PASS | step 1: test_data/TD-TC-018657.step1.auth-only.json; step 2: test_data/TD-TC-018657.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018658 |  | PASS | step 1: test_data/TD-TC-018658.step1.auth-only.json; step 2: test_data/TD-TC-018658.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018659 |  | PASS | step 1: test_data/TD-TC-018659.step1.auth-only.json; step 2: test_data/TD-TC-018659.step2.cancellation.json; step 3: test_data/TD-TC-018659.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018660 |  | PASS | step 1: test_data/TD-TC-018660.step1.auth-only.json; step 2: test_data/TD-TC-018660.step2.cancellation.json; step 3: test_data/TD-TC-018660.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018661 |  | PASS | step 1: test_data/TD-TC-018661.step1.auth-only.json; step 2: test_data/TD-TC-018661.step2.completion.json; step 3: test_data/TD-TC-018661.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018662 |  | PASS | step 1: test_data/TD-TC-018662.step1.auth-only.json; step 2: test_data/TD-TC-018662.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018663 |  | PASS | step 1: test_data/TD-TC-018663.step1.auth-only.json; step 2: test_data/TD-TC-018663.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018664 |  | PASS | test_data/TD-TC-018664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018551 |  | PASS | test_data/TD-TC-018551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018552 |  | PASS | test_data/TD-TC-018552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018553 |  | PASS | test_data/TD-TC-018553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018554 |  | PASS | test_data/TD-TC-018554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018555 |  | PASS | step 1: test_data/TD-TC-018555.step1.auth-only.json; step 2: test_data/TD-TC-018555.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018556 |  | PASS | step 1: test_data/TD-TC-018556.step1.auth-only.json; step 2: test_data/TD-TC-018556.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018557 |  | PASS | step 1: test_data/TD-TC-018557.step1.auth-only.json; step 2: test_data/TD-TC-018557.step2.completion.json; step 3: test_data/TD-TC-018557.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018558 |  | PASS | step 1: test_data/TD-TC-018558.step1.auth-only.json; step 2: test_data/TD-TC-018558.step2.completion.json; step 3: test_data/TD-TC-018558.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018559 |  | PASS | step 1: test_data/TD-TC-018559.step1.auth-only.json; step 2: test_data/TD-TC-018559.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018560 |  | PASS | step 1: test_data/TD-TC-018560.step1.auth-only.json; step 2: test_data/TD-TC-018560.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018561 |  | PASS | step 1: test_data/TD-TC-018561.step1.auth-only.json; step 2: test_data/TD-TC-018561.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018562 |  | PASS | step 1: test_data/TD-TC-018562.step1.auth-only.json; step 2: test_data/TD-TC-018562.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018563 |  | PASS | step 1: test_data/TD-TC-018563.step1.auth-only.json; step 2: test_data/TD-TC-018563.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018564 |  | PASS | step 1: test_data/TD-TC-018564.step1.auth-only.json; step 2: test_data/TD-TC-018564.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018565 |  | PASS | step 1: test_data/TD-TC-018565.step1.auth-only.json; step 2: test_data/TD-TC-018565.step2.cancellation.json; step 3: test_data/TD-TC-018565.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018566 |  | PASS | step 1: test_data/TD-TC-018566.step1.auth-only.json; step 2: test_data/TD-TC-018566.step2.cancellation.json; step 3: test_data/TD-TC-018566.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018567 |  | PASS | step 1: test_data/TD-TC-018567.step1.auth-only.json; step 2: test_data/TD-TC-018567.step2.completion.json; step 3: test_data/TD-TC-018567.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018568 |  | PASS | step 1: test_data/TD-TC-018568.step1.auth-only.json; step 2: test_data/TD-TC-018568.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018569 |  | PASS | test_data/TD-TC-018569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018570 |  | PASS | step 1: test_data/TD-TC-018570.step1.auth-only.json; step 2: test_data/TD-TC-018570.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-018751 |  | PASS | test_data/TD-TC-018751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018572 |  | PASS | test_data/TD-TC-018572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018573 |  | PASS | test_data/TD-TC-018573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018574 |  | PASS | test_data/TD-TC-018574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018575 |  | PASS | test_data/TD-TC-018575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018576 |  | PASS | step 1: test_data/TD-TC-018576.step1.auth-only.json; step 2: test_data/TD-TC-018576.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018577 |  | PASS | step 1: test_data/TD-TC-018577.step1.auth-only.json; step 2: test_data/TD-TC-018577.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018578 |  | PASS | step 1: test_data/TD-TC-018578.step1.auth-only.json; step 2: test_data/TD-TC-018578.step2.completion.json; step 3: test_data/TD-TC-018578.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018579 |  | PASS | step 1: test_data/TD-TC-018579.step1.auth-only.json; step 2: test_data/TD-TC-018579.step2.completion.json; step 3: test_data/TD-TC-018579.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018580 |  | PASS | step 1: test_data/TD-TC-018580.step1.auth-only.json; step 2: test_data/TD-TC-018580.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018581 |  | PASS | step 1: test_data/TD-TC-018581.step1.auth-only.json; step 2: test_data/TD-TC-018581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018582 |  | PASS | step 1: test_data/TD-TC-018582.step1.auth-only.json; step 2: test_data/TD-TC-018582.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018583 |  | PASS | step 1: test_data/TD-TC-018583.step1.auth-only.json; step 2: test_data/TD-TC-018583.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018584 |  | PASS | step 1: test_data/TD-TC-018584.step1.auth-only.json; step 2: test_data/TD-TC-018584.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018585 |  | PASS | step 1: test_data/TD-TC-018585.step1.auth-only.json; step 2: test_data/TD-TC-018585.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018586 |  | PASS | step 1: test_data/TD-TC-018586.step1.auth-only.json; step 2: test_data/TD-TC-018586.step2.cancellation.json; step 3: test_data/TD-TC-018586.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018587 |  | PASS | step 1: test_data/TD-TC-018587.step1.auth-only.json; step 2: test_data/TD-TC-018587.step2.cancellation.json; step 3: test_data/TD-TC-018587.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018588 |  | PASS | step 1: test_data/TD-TC-018588.step1.auth-only.json; step 2: test_data/TD-TC-018588.step2.completion.json; step 3: test_data/TD-TC-018588.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018589 |  | PASS | step 1: test_data/TD-TC-018589.step1.auth-only.json; step 2: test_data/TD-TC-018589.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018590 |  | PASS | test_data/TD-TC-018590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018591 |  | PASS | step 1: test_data/TD-TC-018591.step1.auth-only.json; step 2: test_data/TD-TC-018591.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018741 |  | PASS | test_data/TD-TC-018741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-018749 |  | PASS | test_data/TD-TC-018749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018629 |  | PASS | test_data/TD-TC-018629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018630 |  | PASS | test_data/TD-TC-018630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018631 |  | PASS | test_data/TD-TC-018631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018632 |  | PASS | test_data/TD-TC-018632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018633 |  | PASS | step 1: test_data/TD-TC-018633.step1.auth-only.json; step 2: test_data/TD-TC-018633.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018634 |  | PASS | step 1: test_data/TD-TC-018634.step1.auth-only.json; step 2: test_data/TD-TC-018634.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018635 |  | PASS | step 1: test_data/TD-TC-018635.step1.auth-only.json; step 2: test_data/TD-TC-018635.step2.completion.json; step 3: test_data/TD-TC-018635.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018636 |  | PASS | step 1: test_data/TD-TC-018636.step1.auth-only.json; step 2: test_data/TD-TC-018636.step2.completion.json; step 3: test_data/TD-TC-018636.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018637 |  | PASS | step 1: test_data/TD-TC-018637.step1.auth-only.json; step 2: test_data/TD-TC-018637.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018638 |  | PASS | step 1: test_data/TD-TC-018638.step1.auth-only.json; step 2: test_data/TD-TC-018638.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018639 |  | PASS | step 1: test_data/TD-TC-018639.step1.auth-only.json; step 2: test_data/TD-TC-018639.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018640 |  | PASS | step 1: test_data/TD-TC-018640.step1.auth-only.json; step 2: test_data/TD-TC-018640.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018641 |  | PASS | step 1: test_data/TD-TC-018641.step1.auth-only.json; step 2: test_data/TD-TC-018641.step2.cancellation.json; step 3: test_data/TD-TC-018641.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018642 |  | PASS | step 1: test_data/TD-TC-018642.step1.auth-only.json; step 2: test_data/TD-TC-018642.step2.cancellation.json; step 3: test_data/TD-TC-018642.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018643 |  | PASS | step 1: test_data/TD-TC-018643.step1.auth-only.json; step 2: test_data/TD-TC-018643.step2.completion.json; step 3: test_data/TD-TC-018643.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018644 |  | PASS | step 1: test_data/TD-TC-018644.step1.auth-only.json; step 2: test_data/TD-TC-018644.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018645 |  | PASS | step 1: test_data/TD-TC-018645.step1.auth-only.json; step 2: test_data/TD-TC-018645.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-018646 |  | PASS | test_data/TD-TC-018646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018593 |  | PASS | test_data/TD-TC-018593.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018594 |  | PASS | test_data/TD-TC-018594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018595 |  | PASS | test_data/TD-TC-018595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018596 |  | PASS | test_data/TD-TC-018596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018597 |  | PASS | step 1: test_data/TD-TC-018597.step1.auth-only.json; step 2: test_data/TD-TC-018597.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018598 |  | PASS | step 1: test_data/TD-TC-018598.step1.auth-only.json; step 2: test_data/TD-TC-018598.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018599 |  | PASS | step 1: test_data/TD-TC-018599.step1.auth-only.json; step 2: test_data/TD-TC-018599.step2.completion.json; step 3: test_data/TD-TC-018599.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018600 |  | PASS | step 1: test_data/TD-TC-018600.step1.auth-only.json; step 2: test_data/TD-TC-018600.step2.completion.json; step 3: test_data/TD-TC-018600.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018601 |  | PASS | step 1: test_data/TD-TC-018601.step1.auth-only.json; step 2: test_data/TD-TC-018601.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018602 |  | PASS | step 1: test_data/TD-TC-018602.step1.auth-only.json; step 2: test_data/TD-TC-018602.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018603 |  | PASS | step 1: test_data/TD-TC-018603.step1.auth-only.json; step 2: test_data/TD-TC-018603.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018604 |  | PASS | step 1: test_data/TD-TC-018604.step1.auth-only.json; step 2: test_data/TD-TC-018604.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018605 |  | PASS | step 1: test_data/TD-TC-018605.step1.auth-only.json; step 2: test_data/TD-TC-018605.step2.cancellation.json; step 3: test_data/TD-TC-018605.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018606 |  | PASS | step 1: test_data/TD-TC-018606.step1.auth-only.json; step 2: test_data/TD-TC-018606.step2.cancellation.json; step 3: test_data/TD-TC-018606.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018607 |  | PASS | step 1: test_data/TD-TC-018607.step1.auth-only.json; step 2: test_data/TD-TC-018607.step2.completion.json; step 3: test_data/TD-TC-018607.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018608 |  | PASS | step 1: test_data/TD-TC-018608.step1.auth-only.json; step 2: test_data/TD-TC-018608.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018609 |  | PASS | step 1: test_data/TD-TC-018609.step1.auth-only.json; step 2: test_data/TD-TC-018609.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018726 |  | PASS | test_data/TD-TC-018726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018727 |  | PASS | test_data/TD-TC-018727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018728 |  | PASS | test_data/TD-TC-018728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018729 |  | PASS | step 1: test_data/TD-TC-018729.step1.balance-inquiry.json; step 2: test_data/TD-TC-018729.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018730 |  | PASS | test_data/TD-TC-018730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-018736 |  | PASS | test_data/TD-TC-018736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-018737 |  | PASS | test_data/TD-TC-018737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-018738 |  | PASS | test_data/TD-TC-018738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-018739 |  | PASS | step 1: test_data/TD-TC-018739.step1.balance-inquiry.json; step 2: test_data/TD-TC-018739.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-018740 |  | PASS | test_data/TD-TC-018740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018709 |  | PASS | test_data/TD-TC-018709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018710 |  | PASS | test_data/TD-TC-018710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018711 |  | PASS | test_data/TD-TC-018711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018712 |  | PASS | step 1: test_data/TD-TC-018712.step1.balance-inquiry.json; step 2: test_data/TD-TC-018712.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018713 |  | PASS | test_data/TD-TC-018713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018744 |  | PASS | test_data/TD-TC-018744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-018747 |  | PASS | test_data/TD-TC-018747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-018715 |  | PASS | test_data/TD-TC-018715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-018716 |  | PASS | test_data/TD-TC-018716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-018717 |  | PASS | test_data/TD-TC-018717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-018718 |  | PASS | step 1: test_data/TD-TC-018718.step1.balance-inquiry.json; step 2: test_data/TD-TC-018718.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-018719 |  | PASS | test_data/TD-TC-018719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-018750 |  | PASS | test_data/TD-TC-018750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-018731 |  | PASS | test_data/TD-TC-018731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-018732 |  | PASS | test_data/TD-TC-018732.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-018733 |  | PASS | test_data/TD-TC-018733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-018734 |  | PASS | step 1: test_data/TD-TC-018734.step1.balance-inquiry.json; step 2: test_data/TD-TC-018734.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-018735 |  | PASS | test_data/TD-TC-018735.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-018721 |  | PASS | test_data/TD-TC-018721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-018722 |  | PASS | test_data/TD-TC-018722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-018723 |  | PASS | test_data/TD-TC-018723.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-018724 |  | PASS | step 1: test_data/TD-TC-018724.step1.balance-inquiry.json; step 2: test_data/TD-TC-018724.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018433 |  | PASS | test_data/TD-TC-018433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018434 |  | PASS | test_data/TD-TC-018434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018435 |  | PASS | test_data/TD-TC-018435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018437 |  | PASS | test_data/TD-TC-018437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018438 |  | PASS | test_data/TD-TC-018438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018439 |  | PASS | test_data/TD-TC-018439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018440 |  | PASS | test_data/TD-TC-018440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018441 |  | PASS | test_data/TD-TC-018441.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018443 |  | PASS | test_data/TD-TC-018443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018444 |  | PASS | test_data/TD-TC-018444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018451 |  | PASS | test_data/TD-TC-018451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018452 |  | PASS | test_data/TD-TC-018452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018453 |  | PASS | test_data/TD-TC-018453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018454 |  | PASS | test_data/TD-TC-018454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018455 |  | PASS | step 1: test_data/TD-TC-018455.step1.purchase.json; step 2: test_data/TD-TC-018455.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018456 |  | PASS | step 1: test_data/TD-TC-018456.step1.purchase.json; step 2: test_data/TD-TC-018456.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018457 |  | PASS | step 1: test_data/TD-TC-018457.step1.purchase.json; step 2: test_data/TD-TC-018457.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018458 |  | PASS | step 1: test_data/TD-TC-018458.step1.purchase.json; step 2: test_data/TD-TC-018458.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018459 |  | PASS | step 1: test_data/TD-TC-018459.step1.purchase.json; step 2: test_data/TD-TC-018459.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018460 |  | PASS | step 1: test_data/TD-TC-018460.step1.purchase.json; step 2: test_data/TD-TC-018460.step2.timeout-reversal.json; step 3: test_data/TD-TC-018460.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018461 |  | PASS | step 1: test_data/TD-TC-018461.step1.purchase.json; step 2: test_data/TD-TC-018461.step2.timeout-reversal.json; step 3: test_data/TD-TC-018461.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018462 |  | PASS | step 1: test_data/TD-TC-018462.step1.purchase.json; step 2: test_data/TD-TC-018462.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018463 |  | PASS | step 1: test_data/TD-TC-018463.step1.purchase.json; step 2: test_data/TD-TC-018463.step2.timeout-reversal.json; step 3: test_data/TD-TC-018463.step3.timeout-reversal.json; step 4: test_data/TD-TC-018463.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018464 |  | PASS | step 1: test_data/TD-TC-018464.step1.purchase.json; step 2: test_data/TD-TC-018464.step2.reversal.json; step 3: test_data/TD-TC-018464.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018465 |  | PASS | step 1: test_data/TD-TC-018465.step1.purchase.json; step 2: test_data/TD-TC-018465.step2.timeout-reversal.json; step 3: test_data/TD-TC-018465.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018466 |  | PASS | step 1: test_data/TD-TC-018466.step1.purchase.json; step 2: test_data/TD-TC-018466.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018468 |  | PASS | test_data/TD-TC-018468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018469 |  | PASS | test_data/TD-TC-018469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018471 |  | PASS | test_data/TD-TC-018471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018511 |  | PASS | test_data/TD-TC-018511.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018512 |  | PASS | test_data/TD-TC-018512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018513 |  | PASS | test_data/TD-TC-018513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018515 |  | PASS | test_data/TD-TC-018515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018516 |  | PASS | test_data/TD-TC-018516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018517 |  | PASS | test_data/TD-TC-018517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018518 |  | PASS | test_data/TD-TC-018518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018519 |  | PASS | test_data/TD-TC-018519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018521 |  | PASS | test_data/TD-TC-018521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018522 |  | PASS | test_data/TD-TC-018522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018529 |  | PASS | test_data/TD-TC-018529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018530 |  | PASS | test_data/TD-TC-018530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018531 |  | PASS | test_data/TD-TC-018531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018532 |  | PASS | test_data/TD-TC-018532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018533 |  | PASS | test_data/TD-TC-018533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018534 |  | PASS | step 1: test_data/TD-TC-018534.step1.purchase.json; step 2: test_data/TD-TC-018534.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018535 |  | PASS | step 1: test_data/TD-TC-018535.step1.purchase.json; step 2: test_data/TD-TC-018535.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018536 |  | PASS | step 1: test_data/TD-TC-018536.step1.purchase.json; step 2: test_data/TD-TC-018536.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018537 |  | PASS | step 1: test_data/TD-TC-018537.step1.purchase.json; step 2: test_data/TD-TC-018537.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018538 |  | PASS | step 1: test_data/TD-TC-018538.step1.purchase.json; step 2: test_data/TD-TC-018538.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018539 |  | PASS | step 1: test_data/TD-TC-018539.step1.purchase.json; step 2: test_data/TD-TC-018539.step2.timeout-reversal.json; step 3: test_data/TD-TC-018539.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018540 |  | PASS | step 1: test_data/TD-TC-018540.step1.purchase.json; step 2: test_data/TD-TC-018540.step2.timeout-reversal.json; step 3: test_data/TD-TC-018540.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018541 |  | PASS | step 1: test_data/TD-TC-018541.step1.purchase.json; step 2: test_data/TD-TC-018541.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018542 |  | PASS | step 1: test_data/TD-TC-018542.step1.purchase.json; step 2: test_data/TD-TC-018542.step2.timeout-reversal.json; step 3: test_data/TD-TC-018542.step3.timeout-reversal.json; step 4: test_data/TD-TC-018542.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018543 |  | PASS | step 1: test_data/TD-TC-018543.step1.purchase.json; step 2: test_data/TD-TC-018543.step2.reversal.json; step 3: test_data/TD-TC-018543.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018544 |  | PASS | step 1: test_data/TD-TC-018544.step1.purchase.json; step 2: test_data/TD-TC-018544.step2.timeout-reversal.json; step 3: test_data/TD-TC-018544.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018545 |  | PASS | step 1: test_data/TD-TC-018545.step1.purchase.json; step 2: test_data/TD-TC-018545.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018547 |  | PASS | test_data/TD-TC-018547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018548 |  | PASS | test_data/TD-TC-018548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018550 |  | PASS | test_data/TD-TC-018550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018307 |  | PASS | test_data/TD-TC-018307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018308 |  | PASS | test_data/TD-TC-018308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018309 |  | PASS | test_data/TD-TC-018309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018311 |  | PASS | test_data/TD-TC-018311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018312 |  | PASS | test_data/TD-TC-018312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018313 |  | PASS | test_data/TD-TC-018313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018314 |  | PASS | test_data/TD-TC-018314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018315 |  | PASS | test_data/TD-TC-018315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018317 |  | PASS | test_data/TD-TC-018317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018318 |  | PASS | test_data/TD-TC-018318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018325 |  | PASS | test_data/TD-TC-018325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018326 |  | PASS | test_data/TD-TC-018326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018327 |  | PASS | test_data/TD-TC-018327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018328 |  | PASS | test_data/TD-TC-018328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018329 |  | PASS | test_data/TD-TC-018329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018331 |  | PASS | test_data/TD-TC-018331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018332 |  | PASS | test_data/TD-TC-018332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018333 |  | PASS | test_data/TD-TC-018333.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018334 |  | PASS | step 1: test_data/TD-TC-018334.step1.purchase.json; step 2: test_data/TD-TC-018334.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018335 |  | PASS | step 1: test_data/TD-TC-018335.step1.purchase.json; step 2: test_data/TD-TC-018335.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018336 |  | PASS | step 1: test_data/TD-TC-018336.step1.purchase.json; step 2: test_data/TD-TC-018336.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018337 |  | PASS | step 1: test_data/TD-TC-018337.step1.purchase.json; step 2: test_data/TD-TC-018337.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018338 |  | PASS | step 1: test_data/TD-TC-018338.step1.purchase.json; step 2: test_data/TD-TC-018338.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018339 |  | PASS | step 1: test_data/TD-TC-018339.step1.purchase.json; step 2: test_data/TD-TC-018339.step2.timeout-reversal.json; step 3: test_data/TD-TC-018339.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018340 |  | PASS | step 1: test_data/TD-TC-018340.step1.purchase.json; step 2: test_data/TD-TC-018340.step2.timeout-reversal.json; step 3: test_data/TD-TC-018340.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018341 |  | PASS | step 1: test_data/TD-TC-018341.step1.purchase.json; step 2: test_data/TD-TC-018341.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018342 |  | PASS | step 1: test_data/TD-TC-018342.step1.purchase.json; step 2: test_data/TD-TC-018342.step2.timeout-reversal.json; step 3: test_data/TD-TC-018342.step3.timeout-reversal.json; step 4: test_data/TD-TC-018342.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018343 |  | PASS | step 1: test_data/TD-TC-018343.step1.purchase.json; step 2: test_data/TD-TC-018343.step2.reversal.json; step 3: test_data/TD-TC-018343.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018344 |  | PASS | step 1: test_data/TD-TC-018344.step1.purchase.json; step 2: test_data/TD-TC-018344.step2.timeout-reversal.json; step 3: test_data/TD-TC-018344.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018345 |  | PASS | step 1: test_data/TD-TC-018345.step1.purchase.json; step 2: test_data/TD-TC-018345.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018348 |  | PASS | test_data/TD-TC-018348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018350 |  | PASS | test_data/TD-TC-018350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018351 |  | PASS | test_data/TD-TC-018351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018352 |  | PASS | test_data/TD-TC-018352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018353 |  | PASS | test_data/TD-TC-018353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-018748 |  | PASS | test_data/TD-TC-018748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018354 |  | PASS | test_data/TD-TC-018354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018355 |  | PASS | test_data/TD-TC-018355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018356 |  | PASS | test_data/TD-TC-018356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018358 |  | PASS | test_data/TD-TC-018358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018359 |  | PASS | test_data/TD-TC-018359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018360 |  | PASS | test_data/TD-TC-018360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018361 |  | PASS | test_data/TD-TC-018361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018362 |  | PASS | test_data/TD-TC-018362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018364 |  | PASS | test_data/TD-TC-018364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018365 |  | PASS | test_data/TD-TC-018365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018372 |  | PASS | test_data/TD-TC-018372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018373 |  | PASS | test_data/TD-TC-018373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018374 |  | PASS | test_data/TD-TC-018374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018376 |  | PASS | test_data/TD-TC-018376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018377 |  | PASS | step 1: test_data/TD-TC-018377.step1.purchase.json; step 2: test_data/TD-TC-018377.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018378 |  | PASS | step 1: test_data/TD-TC-018378.step1.purchase.json; step 2: test_data/TD-TC-018378.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018379 |  | PASS | step 1: test_data/TD-TC-018379.step1.purchase.json; step 2: test_data/TD-TC-018379.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018380 |  | PASS | step 1: test_data/TD-TC-018380.step1.purchase.json; step 2: test_data/TD-TC-018380.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018381 |  | PASS | step 1: test_data/TD-TC-018381.step1.purchase.json; step 2: test_data/TD-TC-018381.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018382 |  | PASS | step 1: test_data/TD-TC-018382.step1.purchase.json; step 2: test_data/TD-TC-018382.step2.timeout-reversal.json; step 3: test_data/TD-TC-018382.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018383 |  | PASS | step 1: test_data/TD-TC-018383.step1.purchase.json; step 2: test_data/TD-TC-018383.step2.timeout-reversal.json; step 3: test_data/TD-TC-018383.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018384 |  | PASS | step 1: test_data/TD-TC-018384.step1.purchase.json; step 2: test_data/TD-TC-018384.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018385 |  | PASS | step 1: test_data/TD-TC-018385.step1.purchase.json; step 2: test_data/TD-TC-018385.step2.timeout-reversal.json; step 3: test_data/TD-TC-018385.step3.timeout-reversal.json; step 4: test_data/TD-TC-018385.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018386 |  | PASS | step 1: test_data/TD-TC-018386.step1.purchase.json; step 2: test_data/TD-TC-018386.step2.reversal.json; step 3: test_data/TD-TC-018386.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018387 |  | PASS | step 1: test_data/TD-TC-018387.step1.purchase.json; step 2: test_data/TD-TC-018387.step2.timeout-reversal.json; step 3: test_data/TD-TC-018387.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018388 |  | PASS | step 1: test_data/TD-TC-018388.step1.purchase.json; step 2: test_data/TD-TC-018388.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018391 |  | PASS | test_data/TD-TC-018391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-018393 |  | PASS | test_data/TD-TC-018393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018472 |  | PASS | test_data/TD-TC-018472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018473 |  | PASS | test_data/TD-TC-018473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018474 |  | PASS | test_data/TD-TC-018474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018476 |  | PASS | test_data/TD-TC-018476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018477 |  | PASS | test_data/TD-TC-018477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018478 |  | PASS | test_data/TD-TC-018478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018479 |  | PASS | test_data/TD-TC-018479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018480 |  | PASS | test_data/TD-TC-018480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018482 |  | PASS | test_data/TD-TC-018482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018483 |  | PASS | test_data/TD-TC-018483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018490 |  | PASS | test_data/TD-TC-018490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018491 |  | PASS | test_data/TD-TC-018491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018492 |  | PASS | test_data/TD-TC-018492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018493 |  | PASS | test_data/TD-TC-018493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018494 |  | PASS | step 1: test_data/TD-TC-018494.step1.purchase.json; step 2: test_data/TD-TC-018494.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018495 |  | PASS | step 1: test_data/TD-TC-018495.step1.purchase.json; step 2: test_data/TD-TC-018495.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018496 |  | PASS | step 1: test_data/TD-TC-018496.step1.purchase.json; step 2: test_data/TD-TC-018496.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018497 |  | PASS | step 1: test_data/TD-TC-018497.step1.purchase.json; step 2: test_data/TD-TC-018497.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018498 |  | PASS | step 1: test_data/TD-TC-018498.step1.purchase.json; step 2: test_data/TD-TC-018498.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018499 |  | PASS | step 1: test_data/TD-TC-018499.step1.purchase.json; step 2: test_data/TD-TC-018499.step2.timeout-reversal.json; step 3: test_data/TD-TC-018499.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018500 |  | PASS | step 1: test_data/TD-TC-018500.step1.purchase.json; step 2: test_data/TD-TC-018500.step2.timeout-reversal.json; step 3: test_data/TD-TC-018500.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018501 |  | PASS | step 1: test_data/TD-TC-018501.step1.purchase.json; step 2: test_data/TD-TC-018501.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018502 |  | PASS | step 1: test_data/TD-TC-018502.step1.purchase.json; step 2: test_data/TD-TC-018502.step2.timeout-reversal.json; step 3: test_data/TD-TC-018502.step3.timeout-reversal.json; step 4: test_data/TD-TC-018502.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018503 |  | PASS | step 1: test_data/TD-TC-018503.step1.purchase.json; step 2: test_data/TD-TC-018503.step2.reversal.json; step 3: test_data/TD-TC-018503.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018504 |  | PASS | step 1: test_data/TD-TC-018504.step1.purchase.json; step 2: test_data/TD-TC-018504.step2.timeout-reversal.json; step 3: test_data/TD-TC-018504.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018505 |  | PASS | step 1: test_data/TD-TC-018505.step1.purchase.json; step 2: test_data/TD-TC-018505.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018507 |  | PASS | test_data/TD-TC-018507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018508 |  | PASS | test_data/TD-TC-018508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-018510 |  | PASS | test_data/TD-TC-018510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018394 |  | PASS | test_data/TD-TC-018394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018395 |  | PASS | test_data/TD-TC-018395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018396 |  | PASS | test_data/TD-TC-018396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018398 |  | PASS | test_data/TD-TC-018398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018399 |  | PASS | test_data/TD-TC-018399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018400 |  | PASS | test_data/TD-TC-018400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018401 |  | PASS | test_data/TD-TC-018401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018402 |  | PASS | test_data/TD-TC-018402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018404 |  | PASS | test_data/TD-TC-018404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018405 |  | PASS | test_data/TD-TC-018405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018412 |  | PASS | test_data/TD-TC-018412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018413 |  | PASS | test_data/TD-TC-018413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018414 |  | PASS | test_data/TD-TC-018414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018415 |  | PASS | test_data/TD-TC-018415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018416 |  | PASS | step 1: test_data/TD-TC-018416.step1.purchase.json; step 2: test_data/TD-TC-018416.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018417 |  | PASS | step 1: test_data/TD-TC-018417.step1.purchase.json; step 2: test_data/TD-TC-018417.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018418 |  | PASS | step 1: test_data/TD-TC-018418.step1.purchase.json; step 2: test_data/TD-TC-018418.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018419 |  | PASS | step 1: test_data/TD-TC-018419.step1.purchase.json; step 2: test_data/TD-TC-018419.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018420 |  | PASS | step 1: test_data/TD-TC-018420.step1.purchase.json; step 2: test_data/TD-TC-018420.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018421 |  | PASS | step 1: test_data/TD-TC-018421.step1.purchase.json; step 2: test_data/TD-TC-018421.step2.timeout-reversal.json; step 3: test_data/TD-TC-018421.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018422 |  | PASS | step 1: test_data/TD-TC-018422.step1.purchase.json; step 2: test_data/TD-TC-018422.step2.timeout-reversal.json; step 3: test_data/TD-TC-018422.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018423 |  | PASS | step 1: test_data/TD-TC-018423.step1.purchase.json; step 2: test_data/TD-TC-018423.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018424 |  | PASS | step 1: test_data/TD-TC-018424.step1.purchase.json; step 2: test_data/TD-TC-018424.step2.timeout-reversal.json; step 3: test_data/TD-TC-018424.step3.timeout-reversal.json; step 4: test_data/TD-TC-018424.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018425 |  | PASS | step 1: test_data/TD-TC-018425.step1.purchase.json; step 2: test_data/TD-TC-018425.step2.reversal.json; step 3: test_data/TD-TC-018425.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018426 |  | PASS | step 1: test_data/TD-TC-018426.step1.purchase.json; step 2: test_data/TD-TC-018426.step2.timeout-reversal.json; step 3: test_data/TD-TC-018426.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018427 |  | PASS | step 1: test_data/TD-TC-018427.step1.purchase.json; step 2: test_data/TD-TC-018427.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018430 |  | PASS | test_data/TD-TC-018430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018432 |  | PASS | test_data/TD-TC-018432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018742 |  | PASS | test_data/TD-TC-018742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018688 |  | PASS | test_data/TD-TC-018688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018689 |  | PASS | test_data/TD-TC-018689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018690 |  | PASS | test_data/TD-TC-018690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018691 |  | PASS | step 1: test_data/TD-TC-018691.step1.return.json; step 2: test_data/TD-TC-018691.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018692 |  | PASS | step 1: test_data/TD-TC-018692.step1.return.json; step 2: test_data/TD-TC-018692.step2.void-return.json; step 3: test_data/TD-TC-018692.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018693 |  | PASS | step 1: test_data/TD-TC-018693.step1.return.json; step 2: test_data/TD-TC-018693.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018694 |  | PASS | test_data/TD-TC-018694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018702 |  | PASS | test_data/TD-TC-018702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018703 |  | PASS | test_data/TD-TC-018703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018704 |  | PASS | test_data/TD-TC-018704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018705 |  | PASS | step 1: test_data/TD-TC-018705.step1.return.json; step 2: test_data/TD-TC-018705.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018706 |  | PASS | step 1: test_data/TD-TC-018706.step1.return.json; step 2: test_data/TD-TC-018706.step2.void-return.json; step 3: test_data/TD-TC-018706.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018707 |  | PASS | step 1: test_data/TD-TC-018707.step1.return.json; step 2: test_data/TD-TC-018707.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018708 |  | PASS | test_data/TD-TC-018708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018665 |  | PASS | test_data/TD-TC-018665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018666 |  | PASS | test_data/TD-TC-018666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018667 |  | PASS | test_data/TD-TC-018667.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018668 |  | PASS | step 1: test_data/TD-TC-018668.step1.return.json; step 2: test_data/TD-TC-018668.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018669 |  | PASS | step 1: test_data/TD-TC-018669.step1.return.json; step 2: test_data/TD-TC-018669.step2.void-return.json; step 3: test_data/TD-TC-018669.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018670 |  | PASS | step 1: test_data/TD-TC-018670.step1.return.json; step 2: test_data/TD-TC-018670.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018671 |  | PASS | test_data/TD-TC-018671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT | business_scenario | request | TC-018745 |  | PASS | test_data/TD-TC-018745.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018673 |  | PASS | test_data/TD-TC-018673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018674 |  | PASS | test_data/TD-TC-018674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018675 |  | PASS | test_data/TD-TC-018675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018676 |  | PASS | step 1: test_data/TD-TC-018676.step1.return.json; step 2: test_data/TD-TC-018676.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018677 |  | PASS | step 1: test_data/TD-TC-018677.step1.return.json; step 2: test_data/TD-TC-018677.step2.void-return.json; step 3: test_data/TD-TC-018677.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018678 |  | PASS | step 1: test_data/TD-TC-018678.step1.return.json; step 2: test_data/TD-TC-018678.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018679 |  | PASS | test_data/TD-TC-018679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-018746 |  | PASS | test_data/TD-TC-018746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018695 |  | PASS | test_data/TD-TC-018695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018696 |  | PASS | test_data/TD-TC-018696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018697 |  | PASS | test_data/TD-TC-018697.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018698 |  | PASS | step 1: test_data/TD-TC-018698.step1.return.json; step 2: test_data/TD-TC-018698.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018699 |  | PASS | step 1: test_data/TD-TC-018699.step1.return.json; step 2: test_data/TD-TC-018699.step2.void-return.json; step 3: test_data/TD-TC-018699.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018700 |  | PASS | step 1: test_data/TD-TC-018700.step1.return.json; step 2: test_data/TD-TC-018700.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK | business_scenario | request | TC-018701 |  | PASS | test_data/TD-TC-018701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018681 |  | PASS | test_data/TD-TC-018681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018682 |  | PASS | test_data/TD-TC-018682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018683 |  | PASS | test_data/TD-TC-018683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018684 |  | PASS | step 1: test_data/TD-TC-018684.step1.return.json; step 2: test_data/TD-TC-018684.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018685 |  | PASS | step 1: test_data/TD-TC-018685.step1.return.json; step 2: test_data/TD-TC-018685.step2.void-return.json; step 3: test_data/TD-TC-018685.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE | business_scenario | request | TC-018686 |  | PASS | step 1: test_data/TD-TC-018686.step1.return.json; step 2: test_data/TD-TC-018686.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A1EB8F27 | BUYPASS ATL105 Shazam Debit | TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-A1EB8F27 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Shazam Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018611** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018611.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018612** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018612.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018613** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018613.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018614** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018614.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018615** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018615.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018615.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018615.step2.cancellation.json`
  - **TC-018616** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018616.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018616.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018616.step2.completion.json`
  - **TC-018617** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018617.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018617.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018617.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018617.step3.reversal.json`
  - **TC-018618** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018618.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018618.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018618.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018618.step3.timeout-reversal.json`
  - **TC-018619** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018619.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018619.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018619.step2.completion.json`
  - **TC-018620** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018620.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018620.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018620.step2.completion.json`
  - **TC-018621** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018621.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018621.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018621.step2.cancellation.json`
  - **TC-018622** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018622.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018622.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-018622.step2.split-tender.json`
  - **TC-018623** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018623.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018623.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018623.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-018623.step3.cancellation.json`
  - **TC-018624** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018624.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018624.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018624.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018624.step3.totals.json`
  - **TC-018625** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018625.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018625.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018625.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018625.step3.totals.json`
  - **TC-018626** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018626.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018626.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018626.step2.totals.json`
  - **TC-018627** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018627.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018627.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018627.step2.completion.json`
  - **TC-018628** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe — TC-018628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018628.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018647** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018647.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018648** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018648.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018649** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018649.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018650** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018650.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018651** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018651.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018651.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018651.step2.cancellation.json`
  - **TC-018652** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018652.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018652.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018652.step2.completion.json`
  - **TC-018653** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018653.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018653.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018653.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018653.step3.reversal.json`
  - **TC-018654** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018654.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018654.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018654.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018654.step3.timeout-reversal.json`
  - **TC-018655** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018655.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018655.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018655.step2.completion.json`
  - **TC-018656** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018656.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018656.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018656.step2.completion.json`
  - **TC-018657** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018657.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018657.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018657.step2.cancellation.json`
  - **TC-018658** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018658.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018658.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-018658.step2.split-tender.json`
  - **TC-018659** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018659.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018659.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018659.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-018659.step3.cancellation.json`
  - **TC-018660** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018660.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018660.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018660.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018660.step3.totals.json`
  - **TC-018661** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018661.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018661.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018661.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018661.step3.totals.json`
  - **TC-018662** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018662.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018662.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018662.step2.totals.json`
  - **TC-018663** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018663.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018663.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018663.step2.completion.json`
  - **TC-018664** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device — TC-018664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018664.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018551** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018551.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018552** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018552.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018553** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018553.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018554** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018554.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018555** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018555.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018555.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018555.step2.cancellation.json`
  - **TC-018556** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018556.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018556.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018556.step2.completion.json`
  - **TC-018557** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018557.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018557.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018557.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018557.step3.reversal.json`
  - **TC-018558** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018558.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018558.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018558.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018558.step3.timeout-reversal.json`
  - **TC-018559** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018559.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018559.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018559.step2.completion.json`
  - **TC-018560** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018560.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018560.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018560.step2.completion.json`
  - **TC-018561** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018561.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018561.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018561.step2.cancellation.json`
  - **TC-018562** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018562.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018562.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-018562.step2.split-tender.json`
  - **TC-018563** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018563.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018563.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018563.step2.completion.json`
  - **TC-018564** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018564.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018564.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018564.step2.completion.json`
  - **TC-018565** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018565.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018565.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018565.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-018565.step3.cancellation.json`
  - **TC-018566** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018566.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018566.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018566.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018566.step3.totals.json`
  - **TC-018567** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018567.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018567.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018567.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018567.step3.totals.json`
  - **TC-018568** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018568.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018568.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018568.step2.totals.json`
  - **TC-018569** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018569.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018570** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018570.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018570.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018570.step2.completion.json`
  - **TC-018751** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip — TC-018751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018751.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018572** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018572.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018573** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018573.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018574** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018574.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018575** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018575.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018576** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018576.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018576.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018576.step2.cancellation.json`
  - **TC-018577** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018577.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018577.step2.completion.json`
  - **TC-018578** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018578.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018578.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018578.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018578.step3.reversal.json`
  - **TC-018579** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018579.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018579.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018579.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018579.step3.timeout-reversal.json`
  - **TC-018580** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018580.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018580.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018580.step2.completion.json`
  - **TC-018581** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018581.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018581.step2.completion.json`
  - **TC-018582** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018582.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018582.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018582.step2.cancellation.json`
  - **TC-018583** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018583.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018583.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-018583.step2.split-tender.json`
  - **TC-018584** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018584.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018584.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018584.step2.completion.json`
  - **TC-018585** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018585.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018585.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018585.step2.completion.json`
  - **TC-018586** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018586.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018586.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018586.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-018586.step3.cancellation.json`
  - **TC-018587** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018587.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018587.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018587.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018587.step3.totals.json`
  - **TC-018588** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018588.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018588.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018588.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018588.step3.totals.json`
  - **TC-018589** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018589.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018589.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018589.step2.totals.json`
  - **TC-018590** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018590.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018591** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018591.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018591.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018591.step2.completion.json`
  - **TC-018741** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018741.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-018749** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip — TC-018749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018749.json` — 4 segments, 34 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018629** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018629.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018630** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018630.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018631** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018631.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018632** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018632.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018633** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018633.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018633.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018633.step2.cancellation.json`
  - **TC-018634** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018634.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018634.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018634.step2.completion.json`
  - **TC-018635** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018635.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018635.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018635.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018635.step3.reversal.json`
  - **TC-018636** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018636.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018636.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018636.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018636.step3.timeout-reversal.json`
  - **TC-018637** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018637.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018637.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018637.step2.completion.json`
  - **TC-018638** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018638.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018638.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018638.step2.completion.json`
  - **TC-018639** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018639.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018639.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018639.step2.cancellation.json`
  - **TC-018640** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018640.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018640.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-018640.step2.split-tender.json`
  - **TC-018641** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018641.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018641.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018641.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-018641.step3.cancellation.json`
  - **TC-018642** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018642.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018642.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018642.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018642.step3.totals.json`
  - **TC-018643** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018643.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018643.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018643.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018643.step3.totals.json`
  - **TC-018644** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018644.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018644.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018644.step2.totals.json`
  - **TC-018645** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018645.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018645.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018645.step2.completion.json`
  - **TC-018646** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback — TC-018646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018646.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018593** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018593.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018594** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018594.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018595** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018595.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018596** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018596.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018597** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018597.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018597.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018597.step2.cancellation.json`
  - **TC-018598** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018598.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018598.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018598.step2.completion.json`
  - **TC-018599** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018599.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018599.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018599.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018599.step3.reversal.json`
  - **TC-018600** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018600.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018600.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018600.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018600.step3.timeout-reversal.json`
  - **TC-018601** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018601.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018601.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018601.step2.completion.json`
  - **TC-018602** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018602.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018602.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018602.step2.completion.json`
  - **TC-018603** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018603.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018603.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018603.step2.cancellation.json`
  - **TC-018604** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018604.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018604.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-018604.step2.split-tender.json`
  - **TC-018605** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018605.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018605.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018605.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-018605.step3.cancellation.json`
  - **TC-018606** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018606.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018606.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-018606.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018606.step3.totals.json`
  - **TC-018607** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018607.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018607.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018607.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018607.step3.totals.json`
  - **TC-018608** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018608.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018608.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018608.step2.totals.json`
  - **TC-018609** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe — TC-018609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018609.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018609.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018609.step2.completion.json`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018726** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe — TC-018726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018726.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018727** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe — TC-018727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018727.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018728** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe — TC-018728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018728.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018729** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe — TC-018729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018729.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-018729.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018729.step2.totals.json`
  - **TC-018730** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe — TC-018730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018730.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018736** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-018736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018736.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018737** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-018737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018737.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018738** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-018738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018738.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018739** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-018739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018739.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-018739.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018739.step2.totals.json`
  - **TC-018740** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-018740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018740.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018709** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018709.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018710** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018710.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018711** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018711.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018712** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018712.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-018712.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018712.step2.totals.json`
  - **TC-018713** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018713.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018744** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018744.json` — 4 segments, 31 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018747** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip — TC-018747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018747.json` — 4 segments, 32 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018715** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip — TC-018715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018715.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018716** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip — TC-018716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018716.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018717** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip — TC-018717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018717.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018718** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip — TC-018718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018718.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-018718.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018718.step2.totals.json`
  - **TC-018719** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip — TC-018719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018719.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018750** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip — TC-018750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018750.json` — 4 segments, 33 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018731** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback — TC-018731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018731.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018732** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback — TC-018732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018732.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018733** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback — TC-018733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018733.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018734** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback — TC-018734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018734.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-018734.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018734.step2.totals.json`
  - **TC-018735** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback — TC-018735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018735.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018721** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe — TC-018721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018721.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018722** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe — TC-018722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018722.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018723** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe — TC-018723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018723.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-018724** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe — TC-018724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018724.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-018724.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018724.step2.totals.json`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018433** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018433.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018434** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018434.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018435** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018435.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018437** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018437.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018438** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018438.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018439** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018439.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018440** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018440.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018441** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018441.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018443** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018443.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018444** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018444.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018451** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018451.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018452** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018452.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018453** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018453.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018454** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018454.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018455** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018455.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018455.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018455.step2.reversal.json`
  - **TC-018456** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018456.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018456.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018456.step2.timeout-reversal.json`
  - **TC-018457** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018457.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018457.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018457.step2.void.json`
  - **TC-018458** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018458.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018458.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018458.step2.timeout-reversal.json`
  - **TC-018459** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018459.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018459.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018459.step2.split-tender.json`
  - **TC-018460** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018460.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018460.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018460.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018460.step3.timeout-reversal.json`
  - **TC-018461** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018461.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018461.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018461.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018461.step3.purchase.json`
  - **TC-018462** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018462.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018462.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018462.step2.timeout-reversal.json`
  - **TC-018463** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018463.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018463.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018463.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018463.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018463.step4.timeout-reversal.json`
  - **TC-018464** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018464.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018464.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018464.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018464.step3.totals.json`
  - **TC-018465** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018465.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018465.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018465.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018465.step3.totals.json`
  - **TC-018466** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018466.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018466.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018466.step2.totals.json`
  - **TC-018468** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018468.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018469** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018469.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018471** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe — TC-018471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018471.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018511** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018511.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018512** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018512.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018513** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018515** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018515.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018516** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018516.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018517** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018517.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018518** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018518.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018519** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018519.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018521** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018521.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018522** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018522.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018529** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018529.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018530** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018530.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018531** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018531.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018532** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018532.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018533** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018533.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018534** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018534.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018534.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018534.step2.reversal.json`
  - **TC-018535** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018535.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018535.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018535.step2.timeout-reversal.json`
  - **TC-018536** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018536.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018536.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018536.step2.void.json`
  - **TC-018537** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018537.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018537.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018537.step2.timeout-reversal.json`
  - **TC-018538** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018538.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018538.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018538.step2.split-tender.json`
  - **TC-018539** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018539.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018539.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018539.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018539.step3.timeout-reversal.json`
  - **TC-018540** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018540.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018540.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018540.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018540.step3.purchase.json`
  - **TC-018541** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018541.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018541.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018541.step2.timeout-reversal.json`
  - **TC-018542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018542.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018542.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018542.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018542.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018542.step4.timeout-reversal.json`
  - **TC-018543** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018543.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018543.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018543.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018543.step3.totals.json`
  - **TC-018544** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018544.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018544.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018544.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018544.step3.totals.json`
  - **TC-018545** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018545.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018545.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018545.step2.totals.json`
  - **TC-018547** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018547.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018548** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018548.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018550** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-018550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018550.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018307** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018307.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018308** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018308.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018309** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018309.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018311** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018311.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018312** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018312.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018313** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018313.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018314** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018314.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018315** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018315.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018317** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018317.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018318** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018318.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018325** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018325.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018326** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018326.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018327** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018327.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018328** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018328.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018329** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018329.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018331** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018331.json` — 4 segments, 42 elements (17 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018332** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018332.json` — 4 segments, 39 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018333** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018333.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018334** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018334.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018334.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018334.step2.reversal.json`
  - **TC-018335** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018335.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018335.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018335.step2.timeout-reversal.json`
  - **TC-018336** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018336.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018336.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018336.step2.void.json`
  - **TC-018337** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018337.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018337.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018337.step2.timeout-reversal.json`
  - **TC-018338** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018338.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018338.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018338.step2.split-tender.json`
  - **TC-018339** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018339.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018339.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018339.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018339.step3.timeout-reversal.json`
  - **TC-018340** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018340.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018340.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018340.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018340.step3.purchase.json`
  - **TC-018341** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018341.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018341.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018341.step2.timeout-reversal.json`
  - **TC-018342** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018342.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018342.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018342.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018342.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018342.step4.timeout-reversal.json`
  - **TC-018343** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018343.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018343.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018343.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018343.step3.totals.json`
  - **TC-018344** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018344.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018344.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018344.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018344.step3.totals.json`
  - **TC-018345** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018345.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018345.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018345.step2.totals.json`
  - **TC-018348** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018348.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018350** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018350.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018351** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018351.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018352** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018352.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018353** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018353.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018748** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip — TC-018748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018748.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018354** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018354.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018355** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018355.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018356** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018356.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018358** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018358.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018359** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018359.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018360** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018360.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018361** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018361.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018362** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018362.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018364** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018364.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018365** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018365.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018372** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018372.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018373** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018373.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018374** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018374.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018376** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018376.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018377** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018377.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018377.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018377.step2.reversal.json`
  - **TC-018378** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018378.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018378.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018378.step2.timeout-reversal.json`
  - **TC-018379** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018379.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018379.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018379.step2.void.json`
  - **TC-018380** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018380.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018380.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018380.step2.timeout-reversal.json`
  - **TC-018381** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018381.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018381.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018381.step2.split-tender.json`
  - **TC-018382** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018382.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018382.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018382.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018382.step3.timeout-reversal.json`
  - **TC-018383** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018383.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018383.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018383.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018383.step3.purchase.json`
  - **TC-018384** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018384.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018384.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018384.step2.timeout-reversal.json`
  - **TC-018385** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018385.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018385.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018385.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018385.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018385.step4.timeout-reversal.json`
  - **TC-018386** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018386.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018386.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018386.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018386.step3.totals.json`
  - **TC-018387** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018387.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018387.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018387.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018387.step3.totals.json`
  - **TC-018388** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018388.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018388.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018388.step2.totals.json`
  - **TC-018391** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018391.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018393** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip — TC-018393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018393.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018472** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018472.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018473** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018473.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018474** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018474.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018476** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018476.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018477** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018477.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018478** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018478.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018479** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018479.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018480** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018480.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018482** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018482.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018483** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018483.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018490** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018490.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018491** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018491.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018492** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018492.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018493** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018493.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018494** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018494.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018494.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018494.step2.reversal.json`
  - **TC-018495** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018495.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018495.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018495.step2.timeout-reversal.json`
  - **TC-018496** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018496.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018496.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018496.step2.void.json`
  - **TC-018497** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018497.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018497.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018497.step2.timeout-reversal.json`
  - **TC-018498** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018498.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018498.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018498.step2.split-tender.json`
  - **TC-018499** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018499.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018499.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018499.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018499.step3.timeout-reversal.json`
  - **TC-018500** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018500.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018500.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018500.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018500.step3.purchase.json`
  - **TC-018501** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018501.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018501.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018501.step2.timeout-reversal.json`
  - **TC-018502** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018502.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018502.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018502.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018502.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018502.step4.timeout-reversal.json`
  - **TC-018503** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018503.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018503.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018503.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018503.step3.totals.json`
  - **TC-018504** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018504.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018504.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018504.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018504.step3.totals.json`
  - **TC-018505** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018505.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018505.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018505.step2.totals.json`
  - **TC-018507** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018507.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018508** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018508.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018510** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback — TC-018510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018510.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018394** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018394.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018395** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018395.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018396** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018396.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018398** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018398.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018399** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018399.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018400** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018400.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018401** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018401.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018402** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018402.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018404** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018404.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018405** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018405.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018412** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018412.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018413** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018413.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018414** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018414.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018415** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018415.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018416** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018416.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018416.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018416.step2.reversal.json`
  - **TC-018417** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018417.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018417.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018417.step2.timeout-reversal.json`
  - **TC-018418** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018418.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018418.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018418.step2.void.json`
  - **TC-018419** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018419.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018419.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018419.step2.timeout-reversal.json`
  - **TC-018420** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018420.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018420.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018420.step2.split-tender.json`
  - **TC-018421** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018421.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018421.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018421.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018421.step3.timeout-reversal.json`
  - **TC-018422** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018422.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018422.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018422.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018422.step3.purchase.json`
  - **TC-018423** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018423.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018423.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018423.step2.timeout-reversal.json`
  - **TC-018424** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018424.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018424.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018424.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018424.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018424.step4.timeout-reversal.json`
  - **TC-018425** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018425.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018425.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018425.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018425.step3.totals.json`
  - **TC-018426** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018426.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018426.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018426.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018426.step3.totals.json`
  - **TC-018427** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018427.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018427.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018427.step2.totals.json`
  - **TC-018430** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018430.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018432** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018432.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018742** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe — TC-018742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018742.json` — 3 segments, 20 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 141` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018688** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018688.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018689** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018689.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018690** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018690.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018691** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018691.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018691.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018691.step2.void-return.json`
  - **TC-018692** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018692.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018692.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018692.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018692.step3.totals.json`
  - **TC-018693** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018693.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018693.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018693.step2.totals.json`
  - **TC-018694** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe — TC-018694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018694.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018702** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018702.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018703** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018703.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018704** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018704.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018705** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018705.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018705.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018705.step2.void-return.json`
  - **TC-018706** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018706.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018706.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018706.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018706.step3.totals.json`
  - **TC-018707** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018707.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018707.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018707.step2.totals.json`
  - **TC-018708** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device — TC-018708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018708.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018665** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018665.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018666** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018666.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018667** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018667.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018668** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018668.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018668.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018668.step2.void-return.json`
  - **TC-018669** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018669.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018669.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018669.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018669.step3.totals.json`
  - **TC-018670** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018670.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018670.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018670.step2.totals.json`
  - **TC-018671** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018671.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018745** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip — TC-018745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018745.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018673** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018673.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018674** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018674.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018675** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018675.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018676** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018676.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018676.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018676.step2.void-return.json`
  - **TC-018677** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018677.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018677.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018677.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018677.step3.totals.json`
  - **TC-018678** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018678.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018678.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018678.step2.totals.json`
  - **TC-018679** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018679.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018746** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip — TC-018746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018746.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018695** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018695.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018696** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018696.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018697** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018697.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018698** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018698.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018698.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018698.step2.void-return.json`
  - **TC-018699** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018699.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018699.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018699.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018699.step3.totals.json`
  - **TC-018700** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018700.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018700.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018700.step2.totals.json`
  - **TC-018701** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback — TC-018701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018701.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018681** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe — TC-018681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018681.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018682** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe — TC-018682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018682.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018683** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe — TC-018683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018683.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018684** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe — TC-018684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018684.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018684.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018684.step2.void-return.json`
  - **TC-018685** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe — TC-018685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018685.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018685.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018685.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018685.step3.totals.json`
  - **TC-018686** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe — TC-018686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018686.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018686.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018686.step2.totals.json`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-SHAZAM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Shazam Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
