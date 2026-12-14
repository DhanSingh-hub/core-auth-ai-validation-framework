# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-e5b6268855` · Filter `full-atl105` · Selection `{"network": ["BUYCHECK"], "platform": ["BUYPASS"], "program": ["CHECK"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:21:44.888878+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:21:46.091424+00:00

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
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022748 |  | PASS | test_data/TD-TC-022748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022749 |  | PASS | step 1: test_data/TD-TC-022749.step1.auth-only.json; step 2: test_data/TD-TC-022749.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022750 |  | PASS | step 1: test_data/TD-TC-022750.step1.auth-only.json; step 2: test_data/TD-TC-022750.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022751 |  | PASS | step 1: test_data/TD-TC-022751.step1.auth-only.json; step 2: test_data/TD-TC-022751.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022752 |  | PASS | step 1: test_data/TD-TC-022752.step1.auth-only.json; step 2: test_data/TD-TC-022752.step2.completion.json; step 3: test_data/TD-TC-022752.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022753 |  | PASS | step 1: test_data/TD-TC-022753.step1.auth-only.json; step 2: test_data/TD-TC-022753.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022754 |  | PASS | step 1: test_data/TD-TC-022754.step1.auth-only.json; step 2: test_data/TD-TC-022754.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022755 |  | PASS | test_data/TD-TC-022755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022764 |  | PASS | test_data/TD-TC-022764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022765 |  | PASS | step 1: test_data/TD-TC-022765.step1.auth-only.json; step 2: test_data/TD-TC-022765.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022766 |  | PASS | step 1: test_data/TD-TC-022766.step1.auth-only.json; step 2: test_data/TD-TC-022766.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022767 |  | PASS | step 1: test_data/TD-TC-022767.step1.auth-only.json; step 2: test_data/TD-TC-022767.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022768 |  | PASS | step 1: test_data/TD-TC-022768.step1.auth-only.json; step 2: test_data/TD-TC-022768.step2.completion.json; step 3: test_data/TD-TC-022768.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022769 |  | PASS | step 1: test_data/TD-TC-022769.step1.auth-only.json; step 2: test_data/TD-TC-022769.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022770 |  | PASS | step 1: test_data/TD-TC-022770.step1.auth-only.json; step 2: test_data/TD-TC-022770.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022771 |  | PASS | test_data/TD-TC-022771.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022740 |  | PASS | test_data/TD-TC-022740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022741 |  | PASS | step 1: test_data/TD-TC-022741.step1.auth-only.json; step 2: test_data/TD-TC-022741.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022742 |  | PASS | step 1: test_data/TD-TC-022742.step1.auth-only.json; step 2: test_data/TD-TC-022742.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022743 |  | PASS | step 1: test_data/TD-TC-022743.step1.auth-only.json; step 2: test_data/TD-TC-022743.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022744 |  | PASS | step 1: test_data/TD-TC-022744.step1.auth-only.json; step 2: test_data/TD-TC-022744.step2.completion.json; step 3: test_data/TD-TC-022744.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022745 |  | PASS | step 1: test_data/TD-TC-022745.step1.auth-only.json; step 2: test_data/TD-TC-022745.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022746 |  | PASS | step 1: test_data/TD-TC-022746.step1.auth-only.json; step 2: test_data/TD-TC-022746.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022756 |  | PASS | test_data/TD-TC-022756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022757 |  | PASS | step 1: test_data/TD-TC-022757.step1.auth-only.json; step 2: test_data/TD-TC-022757.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022758 |  | PASS | step 1: test_data/TD-TC-022758.step1.auth-only.json; step 2: test_data/TD-TC-022758.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022759 |  | PASS | step 1: test_data/TD-TC-022759.step1.auth-only.json; step 2: test_data/TD-TC-022759.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022760 |  | PASS | step 1: test_data/TD-TC-022760.step1.auth-only.json; step 2: test_data/TD-TC-022760.step2.completion.json; step 3: test_data/TD-TC-022760.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022761 |  | PASS | step 1: test_data/TD-TC-022761.step1.auth-only.json; step 2: test_data/TD-TC-022761.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022762 |  | PASS | step 1: test_data/TD-TC-022762.step1.auth-only.json; step 2: test_data/TD-TC-022762.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022763 |  | PASS | test_data/TD-TC-022763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL | business_scenario | request | TC-022772 |  | PASS | test_data/TD-TC-022772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-022773 |  | PASS | test_data/TD-TC-022773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022666 |  | PASS | test_data/TD-TC-022666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022668 |  | PASS | test_data/TD-TC-022668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022669 |  | PASS | test_data/TD-TC-022669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022670 |  | PASS | test_data/TD-TC-022670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022672 |  | PASS | test_data/TD-TC-022672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022673 |  | PASS | test_data/TD-TC-022673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022678 |  | PASS | test_data/TD-TC-022678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022679 |  | PASS | test_data/TD-TC-022679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022680 |  | PASS | test_data/TD-TC-022680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022681 |  | PASS | test_data/TD-TC-022681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022682 |  | PASS | step 1: test_data/TD-TC-022682.step1.purchase.json; step 2: test_data/TD-TC-022682.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022683 |  | PASS | step 1: test_data/TD-TC-022683.step1.purchase.json; step 2: test_data/TD-TC-022683.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022686 |  | PASS | test_data/TD-TC-022686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022687 |  | PASS | test_data/TD-TC-022687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022689 |  | PASS | test_data/TD-TC-022689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022715 |  | PASS | test_data/TD-TC-022715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022717 |  | PASS | test_data/TD-TC-022717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022718 |  | PASS | test_data/TD-TC-022718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022719 |  | PASS | test_data/TD-TC-022719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022721 |  | PASS | test_data/TD-TC-022721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022722 |  | PASS | test_data/TD-TC-022722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022727 |  | PASS | test_data/TD-TC-022727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022728 |  | PASS | test_data/TD-TC-022728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022729 |  | PASS | test_data/TD-TC-022729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022730 |  | PASS | test_data/TD-TC-022730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022731 |  | PASS | test_data/TD-TC-022731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022732 |  | PASS | step 1: test_data/TD-TC-022732.step1.purchase.json; step 2: test_data/TD-TC-022732.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022733 |  | PASS | step 1: test_data/TD-TC-022733.step1.purchase.json; step 2: test_data/TD-TC-022733.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022736 |  | PASS | test_data/TD-TC-022736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022737 |  | PASS | test_data/TD-TC-022737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022739 |  | PASS | test_data/TD-TC-022739.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022631 |  | PASS | test_data/TD-TC-022631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022633 |  | PASS | test_data/TD-TC-022633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022634 |  | PASS | test_data/TD-TC-022634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022635 |  | PASS | test_data/TD-TC-022635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022637 |  | PASS | test_data/TD-TC-022637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022638 |  | PASS | test_data/TD-TC-022638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022643 |  | PASS | test_data/TD-TC-022643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022644 |  | PASS | test_data/TD-TC-022644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022645 |  | PASS | test_data/TD-TC-022645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022646 |  | PASS | test_data/TD-TC-022646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022647 |  | PASS | test_data/TD-TC-022647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022648 |  | PASS | test_data/TD-TC-022648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022649 |  | PASS | test_data/TD-TC-022649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022650 |  | PASS | step 1: test_data/TD-TC-022650.step1.purchase.json; step 2: test_data/TD-TC-022650.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022651 |  | PASS | step 1: test_data/TD-TC-022651.step1.purchase.json; step 2: test_data/TD-TC-022651.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022655 |  | PASS | test_data/TD-TC-022655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022657 |  | PASS | test_data/TD-TC-022657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022658 |  | PASS | test_data/TD-TC-022658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022659 |  | PASS | test_data/TD-TC-022659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022660 |  | PASS | test_data/TD-TC-022660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022661 |  | PASS | test_data/TD-TC-022661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022662 |  | PASS | test_data/TD-TC-022662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022663 |  | PASS | test_data/TD-TC-022663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022664 |  | PASS | test_data/TD-TC-022664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022665 |  | PASS | test_data/TD-TC-022665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022690 |  | PASS | test_data/TD-TC-022690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022692 |  | PASS | test_data/TD-TC-022692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022693 |  | PASS | test_data/TD-TC-022693.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022694 |  | PASS | test_data/TD-TC-022694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022696 |  | PASS | test_data/TD-TC-022696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022697 |  | PASS | test_data/TD-TC-022697.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022702 |  | PASS | test_data/TD-TC-022702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022703 |  | PASS | test_data/TD-TC-022703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022704 |  | PASS | test_data/TD-TC-022704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022705 |  | PASS | test_data/TD-TC-022705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022706 |  | PASS | test_data/TD-TC-022706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022707 |  | PASS | step 1: test_data/TD-TC-022707.step1.purchase.json; step 2: test_data/TD-TC-022707.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022708 |  | PASS | step 1: test_data/TD-TC-022708.step1.purchase.json; step 2: test_data/TD-TC-022708.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022711 |  | PASS | test_data/TD-TC-022711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022712 |  | PASS | test_data/TD-TC-022712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL | business_scenario | request | TC-022714 |  | PASS | test_data/TD-TC-022714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-227BFA67 | BUYPASS ATL105 BUYCheck Check | TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-227BFA67 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 BUYCheck Check
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022748** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022748.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022749** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022749.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022749.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022749.step2.completion.json`
  - **TC-022750** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022750.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022750.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022750.step2.completion.json`
  - **TC-022751** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022751.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022751.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022751.step2.completion.json`
  - **TC-022752** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022752.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022752.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022752.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022752.step3.totals.json`
  - **TC-022753** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022753.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022753.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022753.step2.totals.json`
  - **TC-022754** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022754.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022754.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022754.step2.completion.json`
  - **TC-022755** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe — TC-022755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022755.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022764** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022764.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022765** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022765.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022765.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022765.step2.completion.json`
  - **TC-022766** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022766.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022766.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022766.step2.completion.json`
  - **TC-022767** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022767.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022767.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022767.step2.completion.json`
  - **TC-022768** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022768.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022768.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022768.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022768.step3.totals.json`
  - **TC-022769** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022769.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022769.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022769.step2.totals.json`
  - **TC-022770** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022770.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022770.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022770.step2.completion.json`
  - **TC-022771** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device — TC-022771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022771.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022740** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022740.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022741** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022741.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022741.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022741.step2.completion.json`
  - **TC-022742** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022742.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022742.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022742.step2.completion.json`
  - **TC-022743** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022743.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022743.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022743.step2.completion.json`
  - **TC-022744** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022744.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022744.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022744.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022744.step3.totals.json`
  - **TC-022745** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022745.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022745.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022745.step2.totals.json`
  - **TC-022746** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe — TC-022746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022746.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022746.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022746.step2.completion.json`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022756** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022756.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022757** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022757.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022757.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022757.step2.completion.json`
  - **TC-022758** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022758.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022758.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022758.step2.completion.json`
  - **TC-022759** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022759.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022759.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022759.step2.completion.json`
  - **TC-022760** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022760.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022760.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022760.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022760.step3.totals.json`
  - **TC-022761** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022761.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022761.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022761.step2.totals.json`
  - **TC-022762** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022762.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022762.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022762.step2.completion.json`
  - **TC-022763** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022763.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022772** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022772.json` — 4 segments, 28 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 080` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022773** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed — TC-022773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022773.json` — 5 segments, 37 elements (9 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022666** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022666.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022668** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022668.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022669** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022669.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022670** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022670.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022672** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022672.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022673** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022673.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022678** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022678.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022679** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022679.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022680** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022680.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022681** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022681.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022682** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022682.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022682.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022682.step2.split-tender.json`
  - **TC-022683** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022683.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022683.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022683.step2.totals.json`
  - **TC-022686** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022686.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022687** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022687.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022689** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe — TC-022689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022689.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022715** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022715.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022717** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022717.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022718** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022718.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022719** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022719.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022721** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022721.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022722** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022722.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022727** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022727.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022728** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022728.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022729** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022729.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022730** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022730.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022731** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022731.json` — 5 segments, 37 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022732** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022732.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022732.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022732.step2.split-tender.json`
  - **TC-022733** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022733.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022733.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022733.step2.totals.json`
  - **TC-022736** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022736.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022737** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022737.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022739** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device — TC-022739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022739.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022631** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022631.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022633** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022633.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022634** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022634.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022635** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022635.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022637** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022637.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022638** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022638.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022643** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022643.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022644** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022644.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022645** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022645.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022646** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022646.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022647** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022647.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022648** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022648.json` — 4 segments, 38 elements (14 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022649** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022649.json` — 4 segments, 35 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022650** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022650.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022650.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022650.step2.split-tender.json`
  - **TC-022651** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022651.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022651.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022651.step2.totals.json`
  - **TC-022655** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022655.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022657** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022657.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022658** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022658.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022659** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022659.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022660** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022660.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022661** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022661.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 8045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022662** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022662.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022663** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022663.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022664** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022664.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022665** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe — TC-022665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022665.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022690** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022690.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022692** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022692.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022693** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022693.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022694** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022694.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022696** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022696.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022697** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022697.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022702** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022702.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022703** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022703.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022704** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022704.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022705** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022705.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022706** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022706.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022707** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022707.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022707.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022707.step2.split-tender.json`
  - **TC-022708** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022708.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022708.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022708.step2.totals.json`
  - **TC-022711** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022711.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022712** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022712.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022714** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed — TC-022714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022714.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-BUYCHECK-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYCheck Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
