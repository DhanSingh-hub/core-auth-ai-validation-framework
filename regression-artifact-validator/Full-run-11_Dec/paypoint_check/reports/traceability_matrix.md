# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-b367ac8ffb` · Filter `full-atl105` · Selection `{"network": ["PAYPOINT"], "platform": ["BUYPASS"], "program": ["CHECK"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:20:25.546061+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:20:26.863259+00:00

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
| Total scenarios / test cases | 60 / 105 |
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
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015678 |  | PASS | test_data/TD-TC-015678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015679 |  | PASS | step 1: test_data/TD-TC-015679.step1.auth-only.json; step 2: test_data/TD-TC-015679.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015680 |  | PASS | step 1: test_data/TD-TC-015680.step1.auth-only.json; step 2: test_data/TD-TC-015680.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015681 |  | PASS | step 1: test_data/TD-TC-015681.step1.auth-only.json; step 2: test_data/TD-TC-015681.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015682 |  | PASS | step 1: test_data/TD-TC-015682.step1.auth-only.json; step 2: test_data/TD-TC-015682.step2.completion.json; step 3: test_data/TD-TC-015682.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015683 |  | PASS | step 1: test_data/TD-TC-015683.step1.auth-only.json; step 2: test_data/TD-TC-015683.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015684 |  | PASS | step 1: test_data/TD-TC-015684.step1.auth-only.json; step 2: test_data/TD-TC-015684.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015685 |  | PASS | test_data/TD-TC-015685.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015694 |  | PASS | test_data/TD-TC-015694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015695 |  | PASS | step 1: test_data/TD-TC-015695.step1.auth-only.json; step 2: test_data/TD-TC-015695.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015696 |  | PASS | step 1: test_data/TD-TC-015696.step1.auth-only.json; step 2: test_data/TD-TC-015696.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015697 |  | PASS | step 1: test_data/TD-TC-015697.step1.auth-only.json; step 2: test_data/TD-TC-015697.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015698 |  | PASS | step 1: test_data/TD-TC-015698.step1.auth-only.json; step 2: test_data/TD-TC-015698.step2.completion.json; step 3: test_data/TD-TC-015698.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015699 |  | PASS | step 1: test_data/TD-TC-015699.step1.auth-only.json; step 2: test_data/TD-TC-015699.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015700 |  | PASS | step 1: test_data/TD-TC-015700.step1.auth-only.json; step 2: test_data/TD-TC-015700.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015701 |  | PASS | test_data/TD-TC-015701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015670 |  | PASS | test_data/TD-TC-015670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015671 |  | PASS | step 1: test_data/TD-TC-015671.step1.auth-only.json; step 2: test_data/TD-TC-015671.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015672 |  | PASS | step 1: test_data/TD-TC-015672.step1.auth-only.json; step 2: test_data/TD-TC-015672.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015673 |  | PASS | step 1: test_data/TD-TC-015673.step1.auth-only.json; step 2: test_data/TD-TC-015673.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015674 |  | PASS | step 1: test_data/TD-TC-015674.step1.auth-only.json; step 2: test_data/TD-TC-015674.step2.completion.json; step 3: test_data/TD-TC-015674.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015675 |  | PASS | step 1: test_data/TD-TC-015675.step1.auth-only.json; step 2: test_data/TD-TC-015675.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015676 |  | PASS | step 1: test_data/TD-TC-015676.step1.auth-only.json; step 2: test_data/TD-TC-015676.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015686 |  | PASS | test_data/TD-TC-015686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015687 |  | PASS | step 1: test_data/TD-TC-015687.step1.auth-only.json; step 2: test_data/TD-TC-015687.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015688 |  | PASS | step 1: test_data/TD-TC-015688.step1.auth-only.json; step 2: test_data/TD-TC-015688.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015689 |  | PASS | step 1: test_data/TD-TC-015689.step1.auth-only.json; step 2: test_data/TD-TC-015689.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015690 |  | PASS | step 1: test_data/TD-TC-015690.step1.auth-only.json; step 2: test_data/TD-TC-015690.step2.completion.json; step 3: test_data/TD-TC-015690.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015691 |  | PASS | step 1: test_data/TD-TC-015691.step1.auth-only.json; step 2: test_data/TD-TC-015691.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015692 |  | PASS | step 1: test_data/TD-TC-015692.step1.auth-only.json; step 2: test_data/TD-TC-015692.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015693 |  | PASS | test_data/TD-TC-015693.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015702 |  | PASS | test_data/TD-TC-015702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-015703 |  | PASS | test_data/TD-TC-015703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015596 |  | PASS | test_data/TD-TC-015596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015598 |  | PASS | test_data/TD-TC-015598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015599 |  | PASS | test_data/TD-TC-015599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015600 |  | PASS | test_data/TD-TC-015600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015602 |  | PASS | test_data/TD-TC-015602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015603 |  | PASS | test_data/TD-TC-015603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015608 |  | PASS | test_data/TD-TC-015608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015609 |  | PASS | test_data/TD-TC-015609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015610 |  | PASS | test_data/TD-TC-015610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015611 |  | PASS | test_data/TD-TC-015611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015612 |  | PASS | step 1: test_data/TD-TC-015612.step1.purchase.json; step 2: test_data/TD-TC-015612.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015613 |  | PASS | step 1: test_data/TD-TC-015613.step1.purchase.json; step 2: test_data/TD-TC-015613.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015616 |  | PASS | test_data/TD-TC-015616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015617 |  | PASS | test_data/TD-TC-015617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015619 |  | PASS | test_data/TD-TC-015619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015645 |  | PASS | test_data/TD-TC-015645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015647 |  | PASS | test_data/TD-TC-015647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015648 |  | PASS | test_data/TD-TC-015648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015649 |  | PASS | test_data/TD-TC-015649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015651 |  | PASS | test_data/TD-TC-015651.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015652 |  | PASS | test_data/TD-TC-015652.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015657 |  | PASS | test_data/TD-TC-015657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015658 |  | PASS | test_data/TD-TC-015658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015659 |  | PASS | test_data/TD-TC-015659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015660 |  | PASS | test_data/TD-TC-015660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015661 |  | PASS | test_data/TD-TC-015661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015662 |  | PASS | step 1: test_data/TD-TC-015662.step1.purchase.json; step 2: test_data/TD-TC-015662.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015663 |  | PASS | step 1: test_data/TD-TC-015663.step1.purchase.json; step 2: test_data/TD-TC-015663.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015666 |  | PASS | test_data/TD-TC-015666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015667 |  | PASS | test_data/TD-TC-015667.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015669 |  | PASS | test_data/TD-TC-015669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015561 |  | PASS | test_data/TD-TC-015561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015563 |  | PASS | test_data/TD-TC-015563.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015564 |  | PASS | test_data/TD-TC-015564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015565 |  | PASS | test_data/TD-TC-015565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015567 |  | PASS | test_data/TD-TC-015567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015568 |  | PASS | test_data/TD-TC-015568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015573 |  | PASS | test_data/TD-TC-015573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015574 |  | PASS | test_data/TD-TC-015574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015575 |  | PASS | test_data/TD-TC-015575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015576 |  | PASS | test_data/TD-TC-015576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015577 |  | PASS | test_data/TD-TC-015577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015578 |  | PASS | test_data/TD-TC-015578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015579 |  | PASS | test_data/TD-TC-015579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015580 |  | PASS | step 1: test_data/TD-TC-015580.step1.purchase.json; step 2: test_data/TD-TC-015580.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015581 |  | PASS | step 1: test_data/TD-TC-015581.step1.purchase.json; step 2: test_data/TD-TC-015581.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015585 |  | PASS | test_data/TD-TC-015585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015587 |  | PASS | test_data/TD-TC-015587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015588 |  | PASS | test_data/TD-TC-015588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015589 |  | PASS | test_data/TD-TC-015589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015590 |  | PASS | test_data/TD-TC-015590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015591 |  | PASS | test_data/TD-TC-015591.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015592 |  | PASS | test_data/TD-TC-015592.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015593 |  | PASS | test_data/TD-TC-015593.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015594 |  | PASS | test_data/TD-TC-015594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015595 |  | PASS | test_data/TD-TC-015595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015620 |  | PASS | test_data/TD-TC-015620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015622 |  | PASS | test_data/TD-TC-015622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015623 |  | PASS | test_data/TD-TC-015623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015624 |  | PASS | test_data/TD-TC-015624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015626 |  | PASS | test_data/TD-TC-015626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015627 |  | PASS | test_data/TD-TC-015627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015632 |  | PASS | test_data/TD-TC-015632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015633 |  | PASS | test_data/TD-TC-015633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015634 |  | PASS | test_data/TD-TC-015634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015635 |  | PASS | test_data/TD-TC-015635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015636 |  | PASS | test_data/TD-TC-015636.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015637 |  | PASS | step 1: test_data/TD-TC-015637.step1.purchase.json; step 2: test_data/TD-TC-015637.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015638 |  | PASS | step 1: test_data/TD-TC-015638.step1.purchase.json; step 2: test_data/TD-TC-015638.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015641 |  | PASS | test_data/TD-TC-015641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015642 |  | PASS | test_data/TD-TC-015642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015644 |  | PASS | test_data/TD-TC-015644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F444EB32 | BUYPASS ATL105 PayPoint Check | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F444EB32 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 PayPoint Check
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015678** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015678.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015679** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015679.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015679.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015679.step2.completion.json`
  - **TC-015680** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015680.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015680.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015680.step2.completion.json`
  - **TC-015681** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015681.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015681.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015681.step2.completion.json`
  - **TC-015682** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015682.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015682.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015682.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015682.step3.totals.json`
  - **TC-015683** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015683.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015683.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015683.step2.totals.json`
  - **TC-015684** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015684.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015684.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015684.step2.completion.json`
  - **TC-015685** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe — TC-015685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015685.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015694** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015694.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015695** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015695.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015695.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015695.step2.completion.json`
  - **TC-015696** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015696.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015696.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015696.step2.completion.json`
  - **TC-015697** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015697.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015697.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015697.step2.completion.json`
  - **TC-015698** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015698.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015698.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015698.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015698.step3.totals.json`
  - **TC-015699** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015699.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015699.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015699.step2.totals.json`
  - **TC-015700** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015700.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015700.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015700.step2.completion.json`
  - **TC-015701** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device — TC-015701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015701.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015670** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015670.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015671** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015671.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015671.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015671.step2.completion.json`
  - **TC-015672** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015672.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015672.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015672.step2.completion.json`
  - **TC-015673** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015673.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015673.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015673.step2.completion.json`
  - **TC-015674** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015674.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015674.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015674.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015674.step3.totals.json`
  - **TC-015675** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015675.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015675.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015675.step2.totals.json`
  - **TC-015676** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe — TC-015676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015676.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015676.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015676.step2.completion.json`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015686** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015686.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015687** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015687.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015687.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015687.step2.completion.json`
  - **TC-015688** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015688.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015688.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015688.step2.completion.json`
  - **TC-015689** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015689.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015689.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015689.step2.completion.json`
  - **TC-015690** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015690.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015690.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015690.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015690.step3.totals.json`
  - **TC-015691** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015691.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015691.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015691.step2.totals.json`
  - **TC-015692** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015692.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015692.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015692.step2.completion.json`
  - **TC-015693** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015693.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015702** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015702.json` — 4 segments, 28 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 080` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015703** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed — TC-015703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015703.json` — 5 segments, 37 elements (9 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015596** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015596.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015598** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015598.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015599** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015599.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015600** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015600.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015602** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015602.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015603** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015603.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015608** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015608.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015609** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015609.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015610** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015610.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015611** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015611.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015612** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015612.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015612.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015612.step2.split-tender.json`
  - **TC-015613** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015613.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015613.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015613.step2.totals.json`
  - **TC-015616** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015616.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015617** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015617.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015619** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe — TC-015619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015619.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015645** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015645.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015647** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015647.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015648** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015648.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015649** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015649.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015651** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015651.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015652** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015652.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015657** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015657.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015658** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015658.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015659** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015659.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015660** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015660.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015661** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015661.json` — 5 segments, 37 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015662** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015662.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015662.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015662.step2.split-tender.json`
  - **TC-015663** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015663.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015663.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015663.step2.totals.json`
  - **TC-015666** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015666.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015667** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015667.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015669** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device — TC-015669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015669.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015561** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015561.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015563** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015563.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015564** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015564.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015565** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015565.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015567** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015567.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015568** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015568.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015573** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015573.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015574** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015574.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015575** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015575.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015576** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015576.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015577** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015577.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015578** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015578.json` — 4 segments, 38 elements (14 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015579** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015579.json` — 4 segments, 35 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015580** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015580.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015580.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015580.step2.split-tender.json`
  - **TC-015581** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015581.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015581.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015581.step2.totals.json`
  - **TC-015585** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015585.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015587** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015587.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015588** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015588.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015589** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015589.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015590** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015590.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015591** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015591.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 8045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015592** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015592.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015593** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015593.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015594** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015594.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015595** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe — TC-015595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015595.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015620** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015620.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015622** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015622.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015623** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015623.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015624** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015624.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015626** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015626.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015627** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015627.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015632** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015632.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015633** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015633.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015634** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015634.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015635** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015635.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015636** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015636.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015637** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015637.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015637.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015637.step2.split-tender.json`
  - **TC-015638** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015638.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015638.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015638.step2.totals.json`
  - **TC-015641** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015641.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015642** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015642.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015644** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed — TC-015644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015644.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
