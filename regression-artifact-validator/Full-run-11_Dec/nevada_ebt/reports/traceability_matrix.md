# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-67a7faea21` · Filter `full-atl105` · Selection `{"network": ["NEVADA"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:15:02.533534+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:15:04.494581+00:00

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
| Total scenarios / test cases | 112 / 183 |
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
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021777 |  | REJECTED_FINAL | test_data/TD-TC-021777.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021778 |  | REJECTED_FINAL | test_data/TD-TC-021778.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021779 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021779.step1.auth-only.json; step 2: test_data/TD-TC-021779.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021780 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021780.step1.auth-only.json; step 2: test_data/TD-TC-021780.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021781 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021781.step1.auth-only.json; step 2: test_data/TD-TC-021781.step2.completion.json; step 3: test_data/TD-TC-021781.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021782 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021782.step1.auth-only.json; step 2: test_data/TD-TC-021782.step2.completion.json; step 3: test_data/TD-TC-021782.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021783 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021783.step1.auth-only.json; step 2: test_data/TD-TC-021783.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021784 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021784.step1.auth-only.json; step 2: test_data/TD-TC-021784.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021785 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021785.step1.auth-only.json; step 2: test_data/TD-TC-021785.step2.cancellation.json; step 3: test_data/TD-TC-021785.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021786 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021786.step1.auth-only.json; step 2: test_data/TD-TC-021786.step2.cancellation.json; step 3: test_data/TD-TC-021786.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021787 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021787.step1.auth-only.json; step 2: test_data/TD-TC-021787.step2.completion.json; step 3: test_data/TD-TC-021787.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021788 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021788.step1.auth-only.json; step 2: test_data/TD-TC-021788.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021789 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021789.step1.auth-only.json; step 2: test_data/TD-TC-021789.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021790 |  | REJECTED_FINAL | test_data/TD-TC-021790.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021805 |  | REJECTED_FINAL | test_data/TD-TC-021805.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021806 |  | REJECTED_FINAL | test_data/TD-TC-021806.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021807 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021807.step1.auth-only.json; step 2: test_data/TD-TC-021807.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021808 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021808.step1.auth-only.json; step 2: test_data/TD-TC-021808.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021809 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021809.step1.auth-only.json; step 2: test_data/TD-TC-021809.step2.completion.json; step 3: test_data/TD-TC-021809.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021810 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021810.step1.auth-only.json; step 2: test_data/TD-TC-021810.step2.completion.json; step 3: test_data/TD-TC-021810.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021811 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021811.step1.auth-only.json; step 2: test_data/TD-TC-021811.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021812 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021812.step1.auth-only.json; step 2: test_data/TD-TC-021812.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021813 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021813.step1.auth-only.json; step 2: test_data/TD-TC-021813.step2.cancellation.json; step 3: test_data/TD-TC-021813.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021814 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021814.step1.auth-only.json; step 2: test_data/TD-TC-021814.step2.cancellation.json; step 3: test_data/TD-TC-021814.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021815 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021815.step1.auth-only.json; step 2: test_data/TD-TC-021815.step2.completion.json; step 3: test_data/TD-TC-021815.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021816 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021816.step1.auth-only.json; step 2: test_data/TD-TC-021816.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021817 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021817.step1.auth-only.json; step 2: test_data/TD-TC-021817.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021818 |  | REJECTED_FINAL | test_data/TD-TC-021818.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021763 |  | REJECTED_FINAL | test_data/TD-TC-021763.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021764 |  | REJECTED_FINAL | test_data/TD-TC-021764.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021765 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021765.step1.auth-only.json; step 2: test_data/TD-TC-021765.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021766 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021766.step1.auth-only.json; step 2: test_data/TD-TC-021766.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021767 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021767.step1.auth-only.json; step 2: test_data/TD-TC-021767.step2.completion.json; step 3: test_data/TD-TC-021767.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021768 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021768.step1.auth-only.json; step 2: test_data/TD-TC-021768.step2.completion.json; step 3: test_data/TD-TC-021768.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021769 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021769.step1.auth-only.json; step 2: test_data/TD-TC-021769.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021770 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021770.step1.auth-only.json; step 2: test_data/TD-TC-021770.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021771 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021771.step1.auth-only.json; step 2: test_data/TD-TC-021771.step2.cancellation.json; step 3: test_data/TD-TC-021771.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021772 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021772.step1.auth-only.json; step 2: test_data/TD-TC-021772.step2.cancellation.json; step 3: test_data/TD-TC-021772.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021773 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021773.step1.auth-only.json; step 2: test_data/TD-TC-021773.step2.completion.json; step 3: test_data/TD-TC-021773.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021774 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021774.step1.auth-only.json; step 2: test_data/TD-TC-021774.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021775 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021775.step1.auth-only.json; step 2: test_data/TD-TC-021775.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021791 |  | REJECTED_FINAL | test_data/TD-TC-021791.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021792 |  | REJECTED_FINAL | test_data/TD-TC-021792.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021793 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021793.step1.auth-only.json; step 2: test_data/TD-TC-021793.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021794 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021794.step1.auth-only.json; step 2: test_data/TD-TC-021794.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021795 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021795.step1.auth-only.json; step 2: test_data/TD-TC-021795.step2.completion.json; step 3: test_data/TD-TC-021795.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021796 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021796.step1.auth-only.json; step 2: test_data/TD-TC-021796.step2.completion.json; step 3: test_data/TD-TC-021796.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021797 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021797.step1.auth-only.json; step 2: test_data/TD-TC-021797.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021798 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021798.step1.auth-only.json; step 2: test_data/TD-TC-021798.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021799 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021799.step1.auth-only.json; step 2: test_data/TD-TC-021799.step2.cancellation.json; step 3: test_data/TD-TC-021799.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021800 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021800.step1.auth-only.json; step 2: test_data/TD-TC-021800.step2.cancellation.json; step 3: test_data/TD-TC-021800.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021801 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021801.step1.auth-only.json; step 2: test_data/TD-TC-021801.step2.completion.json; step 3: test_data/TD-TC-021801.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021802 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021802.step1.auth-only.json; step 2: test_data/TD-TC-021802.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021803 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021803.step1.auth-only.json; step 2: test_data/TD-TC-021803.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-021804 |  | REJECTED_FINAL | test_data/TD-TC-021804.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021842 |  | REJECTED_FINAL | test_data/TD-TC-021842.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021843 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021843.step1.balance-inquiry.json; step 2: test_data/TD-TC-021843.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021844 |  | REJECTED_FINAL | test_data/TD-TC-021844.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-021848 |  | REJECTED_FINAL | test_data/TD-TC-021848.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-021849 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021849.step1.balance-inquiry.json; step 2: test_data/TD-TC-021849.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-021850 |  | REJECTED_FINAL | test_data/TD-TC-021850.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-021839 |  | REJECTED_FINAL | test_data/TD-TC-021839.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-021840 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021840.step1.balance-inquiry.json; step 2: test_data/TD-TC-021840.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-021845 |  | REJECTED_FINAL | test_data/TD-TC-021845.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-021846 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021846.step1.balance-inquiry.json; step 2: test_data/TD-TC-021846.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-021847 |  | REJECTED_FINAL | test_data/TD-TC-021847.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021672 |  | REJECTED_FINAL | test_data/TD-TC-021672.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021674 |  | REJECTED_FINAL | test_data/TD-TC-021674.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021675 |  | REJECTED_FINAL | test_data/TD-TC-021675.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021676 |  | REJECTED_FINAL | test_data/TD-TC-021676.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021678 |  | REJECTED_FINAL | test_data/TD-TC-021678.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021679 |  | REJECTED_FINAL | test_data/TD-TC-021679.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021683 |  | REJECTED_FINAL | test_data/TD-TC-021683.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021684 |  | REJECTED_FINAL | test_data/TD-TC-021684.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021685 |  | REJECTED_FINAL | test_data/TD-TC-021685.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021686 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021686.step1.purchase.json; step 2: test_data/TD-TC-021686.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021687 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021687.step1.purchase.json; step 2: test_data/TD-TC-021687.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021688 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021688.step1.purchase.json; step 2: test_data/TD-TC-021688.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021689 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021689.step1.purchase.json; step 2: test_data/TD-TC-021689.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021690 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021690.step1.purchase.json; step 2: test_data/TD-TC-021690.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021691 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021691.step1.purchase.json; step 2: test_data/TD-TC-021691.step2.timeout-reversal.json; step 3: test_data/TD-TC-021691.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021692 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021692.step1.purchase.json; step 2: test_data/TD-TC-021692.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021693 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021693.step1.purchase.json; step 2: test_data/TD-TC-021693.step2.timeout-reversal.json; step 3: test_data/TD-TC-021693.step3.timeout-reversal.json; step 4: test_data/TD-TC-021693.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021694 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021694.step1.purchase.json; step 2: test_data/TD-TC-021694.step2.reversal.json; step 3: test_data/TD-TC-021694.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021695 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021695.step1.purchase.json; step 2: test_data/TD-TC-021695.step2.timeout-reversal.json; step 3: test_data/TD-TC-021695.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021696 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021696.step1.purchase.json; step 2: test_data/TD-TC-021696.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021698 |  | REJECTED_FINAL | test_data/TD-TC-021698.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021699 |  | REJECTED_FINAL | test_data/TD-TC-021699.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021701 |  | REJECTED_FINAL | test_data/TD-TC-021701.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021733 |  | REJECTED_FINAL | test_data/TD-TC-021733.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021735 |  | REJECTED_FINAL | test_data/TD-TC-021735.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021736 |  | REJECTED_FINAL | test_data/TD-TC-021736.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021737 |  | REJECTED_FINAL | test_data/TD-TC-021737.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021739 |  | REJECTED_FINAL | test_data/TD-TC-021739.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021740 |  | REJECTED_FINAL | test_data/TD-TC-021740.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021744 |  | REJECTED_FINAL | test_data/TD-TC-021744.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021745 |  | REJECTED_FINAL | test_data/TD-TC-021745.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021746 |  | REJECTED_FINAL | test_data/TD-TC-021746.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021747 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021747.step1.purchase.json; step 2: test_data/TD-TC-021747.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021748 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021748.step1.purchase.json; step 2: test_data/TD-TC-021748.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021749 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021749.step1.purchase.json; step 2: test_data/TD-TC-021749.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021750 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021750.step1.purchase.json; step 2: test_data/TD-TC-021750.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021751 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021751.step1.purchase.json; step 2: test_data/TD-TC-021751.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021752 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021752.step1.purchase.json; step 2: test_data/TD-TC-021752.step2.timeout-reversal.json; step 3: test_data/TD-TC-021752.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021753 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021753.step1.purchase.json; step 2: test_data/TD-TC-021753.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021754 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021754.step1.purchase.json; step 2: test_data/TD-TC-021754.step2.timeout-reversal.json; step 3: test_data/TD-TC-021754.step3.timeout-reversal.json; step 4: test_data/TD-TC-021754.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021755 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021755.step1.purchase.json; step 2: test_data/TD-TC-021755.step2.reversal.json; step 3: test_data/TD-TC-021755.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021756 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021756.step1.purchase.json; step 2: test_data/TD-TC-021756.step2.timeout-reversal.json; step 3: test_data/TD-TC-021756.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021757 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021757.step1.purchase.json; step 2: test_data/TD-TC-021757.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021759 |  | REJECTED_FINAL | test_data/TD-TC-021759.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021760 |  | REJECTED_FINAL | test_data/TD-TC-021760.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021762 |  | REJECTED_FINAL | test_data/TD-TC-021762.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021636 |  | REJECTED_FINAL | test_data/TD-TC-021636.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021638 |  | REJECTED_FINAL | test_data/TD-TC-021638.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021639 |  | REJECTED_FINAL | test_data/TD-TC-021639.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021640 |  | REJECTED_FINAL | test_data/TD-TC-021640.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021642 |  | REJECTED_FINAL | test_data/TD-TC-021642.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021643 |  | REJECTED_FINAL | test_data/TD-TC-021643.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021647 |  | REJECTED_FINAL | test_data/TD-TC-021647.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021648 |  | REJECTED_FINAL | test_data/TD-TC-021648.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021649 |  | REJECTED_FINAL | test_data/TD-TC-021649.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021650 |  | REJECTED_FINAL | test_data/TD-TC-021650.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021651 |  | REJECTED_FINAL | test_data/TD-TC-021651.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021652 |  | REJECTED_FINAL | test_data/TD-TC-021652.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021653 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021653.step1.purchase.json; step 2: test_data/TD-TC-021653.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021654 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021654.step1.purchase.json; step 2: test_data/TD-TC-021654.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021655 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021655.step1.purchase.json; step 2: test_data/TD-TC-021655.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021656 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021656.step1.purchase.json; step 2: test_data/TD-TC-021656.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021657 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021657.step1.purchase.json; step 2: test_data/TD-TC-021657.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021658 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021658.step1.purchase.json; step 2: test_data/TD-TC-021658.step2.timeout-reversal.json; step 3: test_data/TD-TC-021658.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021659 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021659.step1.purchase.json; step 2: test_data/TD-TC-021659.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021660 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021660.step1.purchase.json; step 2: test_data/TD-TC-021660.step2.timeout-reversal.json; step 3: test_data/TD-TC-021660.step3.timeout-reversal.json; step 4: test_data/TD-TC-021660.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021661 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021661.step1.purchase.json; step 2: test_data/TD-TC-021661.step2.reversal.json; step 3: test_data/TD-TC-021661.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021662 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021662.step1.purchase.json; step 2: test_data/TD-TC-021662.step2.timeout-reversal.json; step 3: test_data/TD-TC-021662.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021663 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021663.step1.purchase.json; step 2: test_data/TD-TC-021663.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021666 |  | REJECTED_FINAL | test_data/TD-TC-021666.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021668 |  | REJECTED_FINAL | test_data/TD-TC-021668.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021669 |  | REJECTED_FINAL | test_data/TD-TC-021669.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021670 |  | REJECTED_FINAL | test_data/TD-TC-021670.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021671 |  | REJECTED_FINAL | test_data/TD-TC-021671.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021702 |  | REJECTED_FINAL | test_data/TD-TC-021702.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021704 |  | REJECTED_FINAL | test_data/TD-TC-021704.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021705 |  | REJECTED_FINAL | test_data/TD-TC-021705.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021706 |  | REJECTED_FINAL | test_data/TD-TC-021706.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021708 |  | REJECTED_FINAL | test_data/TD-TC-021708.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021709 |  | REJECTED_FINAL | test_data/TD-TC-021709.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021713 |  | REJECTED_FINAL | test_data/TD-TC-021713.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021714 |  | REJECTED_FINAL | test_data/TD-TC-021714.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021715 |  | REJECTED_FINAL | test_data/TD-TC-021715.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021716 |  | REJECTED_FINAL | test_data/TD-TC-021716.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021717 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021717.step1.purchase.json; step 2: test_data/TD-TC-021717.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021718 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021718.step1.purchase.json; step 2: test_data/TD-TC-021718.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021719 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021719.step1.purchase.json; step 2: test_data/TD-TC-021719.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021720 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021720.step1.purchase.json; step 2: test_data/TD-TC-021720.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021721 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021721.step1.purchase.json; step 2: test_data/TD-TC-021721.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021722 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021722.step1.purchase.json; step 2: test_data/TD-TC-021722.step2.timeout-reversal.json; step 3: test_data/TD-TC-021722.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021723 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021723.step1.purchase.json; step 2: test_data/TD-TC-021723.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021724 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021724.step1.purchase.json; step 2: test_data/TD-TC-021724.step2.timeout-reversal.json; step 3: test_data/TD-TC-021724.step3.timeout-reversal.json; step 4: test_data/TD-TC-021724.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021725 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021725.step1.purchase.json; step 2: test_data/TD-TC-021725.step2.reversal.json; step 3: test_data/TD-TC-021725.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021726 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021726.step1.purchase.json; step 2: test_data/TD-TC-021726.step2.timeout-reversal.json; step 3: test_data/TD-TC-021726.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021727 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021727.step1.purchase.json; step 2: test_data/TD-TC-021727.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021729 |  | REJECTED_FINAL | test_data/TD-TC-021729.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021730 |  | REJECTED_FINAL | test_data/TD-TC-021730.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL | business_scenario | request | TC-021732 |  | REJECTED_FINAL | test_data/TD-TC-021732.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021824 |  | REJECTED_FINAL | test_data/TD-TC-021824.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021825 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021825.step1.return.json; step 2: test_data/TD-TC-021825.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021826 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021826.step1.return.json; step 2: test_data/TD-TC-021826.step2.void-return.json; step 3: test_data/TD-TC-021826.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021827 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021827.step1.return.json; step 2: test_data/TD-TC-021827.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021828 |  | REJECTED_FINAL | test_data/TD-TC-021828.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021834 |  | REJECTED_FINAL | test_data/TD-TC-021834.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021835 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021835.step1.return.json; step 2: test_data/TD-TC-021835.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021836 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021836.step1.return.json; step 2: test_data/TD-TC-021836.step2.void-return.json; step 3: test_data/TD-TC-021836.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021837 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021837.step1.return.json; step 2: test_data/TD-TC-021837.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021838 |  | REJECTED_FINAL | test_data/TD-TC-021838.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE | business_scenario | request | TC-021819 |  | REJECTED_FINAL | test_data/TD-TC-021819.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE | business_scenario | request | TC-021820 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021820.step1.return.json; step 2: test_data/TD-TC-021820.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE | business_scenario | request | TC-021821 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021821.step1.return.json; step 2: test_data/TD-TC-021821.step2.void-return.json; step 3: test_data/TD-TC-021821.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE | business_scenario | request | TC-021822 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021822.step1.return.json; step 2: test_data/TD-TC-021822.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL | business_scenario | request | TC-021829 |  | REJECTED_FINAL | test_data/TD-TC-021829.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL | business_scenario | request | TC-021830 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021830.step1.return.json; step 2: test_data/TD-TC-021830.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL | business_scenario | request | TC-021831 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021831.step1.return.json; step 2: test_data/TD-TC-021831.step2.void-return.json; step 3: test_data/TD-TC-021831.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL | business_scenario | request | TC-021832 |  | REJECTED_FINAL | step 1: test_data/TD-TC-021832.step1.return.json; step 2: test_data/TD-TC-021832.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL | business_scenario | request | TC-021833 |  | REJECTED_FINAL | test_data/TD-TC-021833.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-050AAAF3 | BUYPASS ATL105 Nevada EBT | TS-ATL105-EBT-NEVADA-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-050AAAF3 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Nevada EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021777** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021777 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021777.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021778** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021778 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021778.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021779** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021779 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021779.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021779.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021779.step2.cancellation.json`
  - **TC-021780** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021780 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021780.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021780.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021780.step2.completion.json`
  - **TC-021781** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021781 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021781.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021781.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021781.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021781.step3.reversal.json`
  - **TC-021782** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021782 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021782.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021782.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021782.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021782.step3.timeout-reversal.json`
  - **TC-021783** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021783 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021783.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021783.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021783.step2.completion.json`
  - **TC-021784** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021784 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021784.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021784.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021784.step2.completion.json`
  - **TC-021785** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021785 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021785.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021785.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021785.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-021785.step3.cancellation.json`
  - **TC-021786** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021786 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021786.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021786.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021786.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021786.step3.totals.json`
  - **TC-021787** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021787 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021787.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021787.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021787.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021787.step3.totals.json`
  - **TC-021788** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021788 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021788.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021788.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021788.step2.totals.json`
  - **TC-021789** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021789 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021789.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021789.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021789.step2.completion.json`
  - **TC-021790** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe — TC-021790 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021790.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021805** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021805 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021805.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021806** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021806 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021806.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021807** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021807 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021807.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021807.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021807.step2.cancellation.json`
  - **TC-021808** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021808 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021808.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021808.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021808.step2.completion.json`
  - **TC-021809** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021809 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021809.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021809.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021809.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021809.step3.reversal.json`
  - **TC-021810** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021810 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021810.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021810.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021810.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021810.step3.timeout-reversal.json`
  - **TC-021811** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021811 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021811.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021811.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021811.step2.completion.json`
  - **TC-021812** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021812 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021812.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021812.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021812.step2.completion.json`
  - **TC-021813** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021813 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021813.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021813.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021813.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-021813.step3.cancellation.json`
  - **TC-021814** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021814 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021814.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021814.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021814.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021814.step3.totals.json`
  - **TC-021815** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021815 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021815.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021815.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021815.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021815.step3.totals.json`
  - **TC-021816** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021816 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021816.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021816.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021816.step2.totals.json`
  - **TC-021817** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021817 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021817.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021817.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021817.step2.completion.json`
  - **TC-021818** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device — TC-021818 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021818.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021763** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021763 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021763.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021764** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021764 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021764.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021765** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021765 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021765.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021765.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021765.step2.cancellation.json`
  - **TC-021766** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021766 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021766.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021766.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021766.step2.completion.json`
  - **TC-021767** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021767 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021767.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021767.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021767.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021767.step3.reversal.json`
  - **TC-021768** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021768 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021768.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021768.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021768.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021768.step3.timeout-reversal.json`
  - **TC-021769** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021769 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021769.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021769.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021769.step2.completion.json`
  - **TC-021770** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021770 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021770.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021770.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021770.step2.completion.json`
  - **TC-021771** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021771 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021771.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021771.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021771.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-021771.step3.cancellation.json`
  - **TC-021772** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021772 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021772.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021772.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021772.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021772.step3.totals.json`
  - **TC-021773** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021773 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021773.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021773.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021773.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021773.step3.totals.json`
  - **TC-021774** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021774 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021774.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021774.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021774.step2.totals.json`
  - **TC-021775** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe — TC-021775 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021775.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021775.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021775.step2.completion.json`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021791** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021791 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021791.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021792** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021792 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021792.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021793** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021793 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021793.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021793.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021793.step2.cancellation.json`
  - **TC-021794** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021794 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021794.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021794.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021794.step2.completion.json`
  - **TC-021795** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021795 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021795.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021795.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021795.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021795.step3.reversal.json`
  - **TC-021796** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021796 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021796.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021796.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021796.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021796.step3.timeout-reversal.json`
  - **TC-021797** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021797 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021797.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021797.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021797.step2.completion.json`
  - **TC-021798** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021798 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021798.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021798.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021798.step2.completion.json`
  - **TC-021799** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021799 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021799.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021799.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021799.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-021799.step3.cancellation.json`
  - **TC-021800** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021800 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021800.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021800.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-021800.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021800.step3.totals.json`
  - **TC-021801** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021801 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021801.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021801.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021801.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021801.step3.totals.json`
  - **TC-021802** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021802 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021802.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021802.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021802.step2.totals.json`
  - **TC-021803** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021803 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021803.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021803.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021803.step2.completion.json`
  - **TC-021804** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed — TC-021804 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021804.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021842** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe — TC-021842 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021842.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-021843** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe — TC-021843 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021843.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-021843.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021843.step2.totals.json`
  - **TC-021844** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe — TC-021844 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021844.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021848** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-021848 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021848.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-021849** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-021849 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021849.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-021849.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021849.step2.totals.json`
  - **TC-021850** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-021850 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021850.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021839** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe — TC-021839 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021839.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-021840** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe — TC-021840 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021840.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-021840.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021840.step2.totals.json`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021845** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed — TC-021845 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021845.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-021846** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed — TC-021846 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021846.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-021846.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021846.step2.totals.json`
  - **TC-021847** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed — TC-021847 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021847.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021672** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021672 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021672.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021674** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021674 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021674.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021675** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021675 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021675.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021676** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021676 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021676.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021678** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021678 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021678.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021679** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021679 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021679.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021683** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021683 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021683.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021684** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021684 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021684.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021685** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021685 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021685.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021686** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021686 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021686.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021686.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021686.step2.reversal.json`
  - **TC-021687** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021687 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021687.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021687.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021687.step2.timeout-reversal.json`
  - **TC-021688** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021688 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021688.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021688.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021688.step2.void.json`
  - **TC-021689** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021689 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021689.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021689.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021689.step2.timeout-reversal.json`
  - **TC-021690** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021690 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021690.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021690.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021690.step2.split-tender.json`
  - **TC-021691** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021691 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021691.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021691.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021691.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021691.step3.purchase.json`
  - **TC-021692** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021692 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021692.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021692.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021692.step2.timeout-reversal.json`
  - **TC-021693** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021693 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021693.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021693.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021693.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021693.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021693.step4.timeout-reversal.json`
  - **TC-021694** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021694 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021694.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021694.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021694.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021694.step3.totals.json`
  - **TC-021695** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021695 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021695.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021695.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021695.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021695.step3.totals.json`
  - **TC-021696** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021696 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021696.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021696.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021696.step2.totals.json`
  - **TC-021698** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021698 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021698.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021699** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021699 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021699.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021701** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe — TC-021701 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021701.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021733** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021733 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021733.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021735** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021735 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021735.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021736** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021736 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021736.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021737** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021737 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021737.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021739** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021739 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021739.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021740** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021740 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021740.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021744** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021744 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021744.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021745** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021745 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021745.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021746** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021746 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021746.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021747** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021747 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021747.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021747.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021747.step2.reversal.json`
  - **TC-021748** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021748 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021748.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021748.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021748.step2.timeout-reversal.json`
  - **TC-021749** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021749 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021749.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021749.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021749.step2.void.json`
  - **TC-021750** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021750 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021750.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021750.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021750.step2.timeout-reversal.json`
  - **TC-021751** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021751 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021751.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021751.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021751.step2.split-tender.json`
  - **TC-021752** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021752 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021752.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021752.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021752.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021752.step3.purchase.json`
  - **TC-021753** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021753 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021753.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021753.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021753.step2.timeout-reversal.json`
  - **TC-021754** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021754 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021754.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021754.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021754.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021754.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021754.step4.timeout-reversal.json`
  - **TC-021755** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021755 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021755.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021755.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021755.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021755.step3.totals.json`
  - **TC-021756** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021756 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021756.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021756.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021756.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021756.step3.totals.json`
  - **TC-021757** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021757 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021757.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021757.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021757.step2.totals.json`
  - **TC-021759** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021759 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021759.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021760** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021760 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021760.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021762** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-021762 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021762.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021636** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021636 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021636.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021638** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021638 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021638.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021639** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021639 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021639.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021640** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021640 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021640.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021642** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021642 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021642.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021643** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021643 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021643.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021647** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021647 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021647.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021648** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021648 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021648.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021649** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021649 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021649.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021650** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021650 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021650.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021651** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021651 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021651.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021652** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021652 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021652.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021653** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021653 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021653.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021653.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021653.step2.reversal.json`
  - **TC-021654** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021654 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021654.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021654.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021654.step2.timeout-reversal.json`
  - **TC-021655** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021655 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021655.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021655.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021655.step2.void.json`
  - **TC-021656** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021656 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021656.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021656.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021656.step2.timeout-reversal.json`
  - **TC-021657** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021657 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021657.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021657.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021657.step2.split-tender.json`
  - **TC-021658** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021658 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021658.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021658.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021658.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021658.step3.purchase.json`
  - **TC-021659** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021659 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021659.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021659.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021659.step2.timeout-reversal.json`
  - **TC-021660** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021660 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021660.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021660.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021660.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021660.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021660.step4.timeout-reversal.json`
  - **TC-021661** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021661 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021661.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021661.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021661.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021661.step3.totals.json`
  - **TC-021662** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021662 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021662.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021662.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021662.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021662.step3.totals.json`
  - **TC-021663** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021663 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021663.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021663.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021663.step2.totals.json`
  - **TC-021666** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021666 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021666.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021668** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021668 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021668.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021669** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021669 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021669.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021670** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021670 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021670.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021671** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe — TC-021671 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021671.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021702** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021702 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021702.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021704** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021704 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021704.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021705** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021705 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021705.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021706** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021706 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021706.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021708** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021708 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021708.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021709** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021709 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021709.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021713** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021713 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021713.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021714** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021714 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021714.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021715** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021715 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021715.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021716** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021716 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021716.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021717** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021717 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021717.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021717.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021717.step2.reversal.json`
  - **TC-021718** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021718 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021718.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021718.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021718.step2.timeout-reversal.json`
  - **TC-021719** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021719 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021719.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021719.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021719.step2.void.json`
  - **TC-021720** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021720 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021720.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021720.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021720.step2.timeout-reversal.json`
  - **TC-021721** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021721 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021721.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021721.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021721.step2.split-tender.json`
  - **TC-021722** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021722 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021722.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021722.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021722.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-021722.step3.purchase.json`
  - **TC-021723** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021723 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021723.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021723.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021723.step2.timeout-reversal.json`
  - **TC-021724** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021724 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021724.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021724.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021724.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021724.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021724.step4.timeout-reversal.json`
  - **TC-021725** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021725 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021725.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021725.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021725.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021725.step3.totals.json`
  - **TC-021726** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021726 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021726.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021726.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-021726.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021726.step3.totals.json`
  - **TC-021727** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021727 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021727.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021727.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021727.step2.totals.json`
  - **TC-021729** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021729 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021729.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021730** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021730 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021730.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021732** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed — TC-021732 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021732.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021824** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe — TC-021824 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021824.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021825** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe — TC-021825 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021825.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021825.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021825.step2.void-return.json`
  - **TC-021826** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe — TC-021826 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021826.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021826.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021826.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021826.step3.totals.json`
  - **TC-021827** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe — TC-021827 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021827.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021827.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021827.step2.totals.json`
  - **TC-021828** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe — TC-021828 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021828.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021834** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device — TC-021834 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021834.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021835** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device — TC-021835 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021835.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021835.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021835.step2.void-return.json`
  - **TC-021836** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device — TC-021836 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021836.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021836.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021836.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021836.step3.totals.json`
  - **TC-021837** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device — TC-021837 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021837.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021837.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021837.step2.totals.json`
  - **TC-021838** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device — TC-021838 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021838.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021819** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe — TC-021819 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021819.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021820** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe — TC-021820 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021820.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021820.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021820.step2.void-return.json`
  - **TC-021821** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe — TC-021821 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021821.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021821.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021821.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021821.step3.totals.json`
  - **TC-021822** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe — TC-021822 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021822.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021822.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021822.step2.totals.json`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021829** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed — TC-021829 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021829.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021830** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed — TC-021830 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021830.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021830.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021830.step2.void-return.json`
  - **TC-021831** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed — TC-021831 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021831.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021831.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021831.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021831.step3.totals.json`
  - **TC-021832** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed — TC-021832 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021832.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021832.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021832.step2.totals.json`
  - **TC-021833** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed — TC-021833 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-021833.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-NEVADA-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Nevada EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
