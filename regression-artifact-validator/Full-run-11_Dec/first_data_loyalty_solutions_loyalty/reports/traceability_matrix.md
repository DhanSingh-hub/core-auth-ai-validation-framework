# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-2f73776bbb` · Filter `full-atl105` · Selection `{"network": ["FIRST_DATA_LOYALTY_SOLUTIONS"], "platform": ["BUYPASS"], "program": ["LOYALTY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:00:46.216633+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:00:47.813204+00:00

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
| Total scenarios / test cases | 52 / 84 |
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
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011500 |  | PASS | test_data/TD-TC-011500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011501 |  | PASS | step 1: test_data/TD-TC-011501.step1.loyalty-advice.json; step 2: test_data/TD-TC-011501.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011502 |  | PASS | test_data/TD-TC-011502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE | business_scenario | request | TC-011507 |  | PASS | test_data/TD-TC-011507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE | business_scenario | request | TC-011508 |  | PASS | step 1: test_data/TD-TC-011508.step1.loyalty-advice.json; step 2: test_data/TD-TC-011508.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE | business_scenario | request | TC-011509 |  | PASS | test_data/TD-TC-011509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE | business_scenario | request | TC-011497 |  | PASS | test_data/TD-TC-011497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE | business_scenario | request | TC-011498 |  | PASS | step 1: test_data/TD-TC-011498.step1.loyalty-advice.json; step 2: test_data/TD-TC-011498.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE | business_scenario | request | TC-011499 |  | PASS | test_data/TD-TC-011499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL | business_scenario | request | TC-011503 |  | PASS | test_data/TD-TC-011503.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL | business_scenario | request | TC-011505 |  | PASS | step 1: test_data/TD-TC-011505.step1.loyalty-advice.json; step 2: test_data/TD-TC-011505.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL | business_scenario | request | TC-011506 |  | PASS | test_data/TD-TC-011506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011403 |  | PASS | test_data/TD-TC-011403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011414 |  | PASS | test_data/TD-TC-011414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011415 |  | PASS | test_data/TD-TC-011415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011418 |  | PASS | test_data/TD-TC-011418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011419 |  | PASS | step 1: test_data/TD-TC-011419.step1.purchase.json; step 2: test_data/TD-TC-011419.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011420 |  | PASS | step 1: test_data/TD-TC-011420.step1.purchase.json; step 2: test_data/TD-TC-011420.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011421 |  | PASS | step 1: test_data/TD-TC-011421.step1.purchase.json; step 2: test_data/TD-TC-011421.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011422 |  | PASS | step 1: test_data/TD-TC-011422.step1.purchase.json; step 2: test_data/TD-TC-011422.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011423 |  | PASS | step 1: test_data/TD-TC-011423.step1.purchase.json; step 2: test_data/TD-TC-011423.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011424 |  | PASS | step 1: test_data/TD-TC-011424.step1.purchase.json; step 2: test_data/TD-TC-011424.step2.timeout-reversal.json; step 3: test_data/TD-TC-011424.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011425 |  | PASS | step 1: test_data/TD-TC-011425.step1.purchase.json; step 2: test_data/TD-TC-011425.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011426 |  | PASS | step 1: test_data/TD-TC-011426.step1.purchase.json; step 2: test_data/TD-TC-011426.step2.timeout-reversal.json; step 3: test_data/TD-TC-011426.step3.timeout-reversal.json; step 4: test_data/TD-TC-011426.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011427 |  | PASS | step 1: test_data/TD-TC-011427.step1.purchase.json; step 2: test_data/TD-TC-011427.step2.reversal.json; step 3: test_data/TD-TC-011427.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011428 |  | PASS | step 1: test_data/TD-TC-011428.step1.purchase.json; step 2: test_data/TD-TC-011428.step2.timeout-reversal.json; step 3: test_data/TD-TC-011428.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011429 |  | PASS | step 1: test_data/TD-TC-011429.step1.purchase.json; step 2: test_data/TD-TC-011429.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011432 |  | PASS | test_data/TD-TC-011432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011466 |  | PASS | test_data/TD-TC-011466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011477 |  | PASS | test_data/TD-TC-011477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011478 |  | PASS | test_data/TD-TC-011478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011481 |  | PASS | test_data/TD-TC-011481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011482 |  | PASS | step 1: test_data/TD-TC-011482.step1.purchase.json; step 2: test_data/TD-TC-011482.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011483 |  | PASS | step 1: test_data/TD-TC-011483.step1.purchase.json; step 2: test_data/TD-TC-011483.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011484 |  | PASS | step 1: test_data/TD-TC-011484.step1.purchase.json; step 2: test_data/TD-TC-011484.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011485 |  | PASS | step 1: test_data/TD-TC-011485.step1.purchase.json; step 2: test_data/TD-TC-011485.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011486 |  | PASS | step 1: test_data/TD-TC-011486.step1.purchase.json; step 2: test_data/TD-TC-011486.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011487 |  | PASS | step 1: test_data/TD-TC-011487.step1.purchase.json; step 2: test_data/TD-TC-011487.step2.timeout-reversal.json; step 3: test_data/TD-TC-011487.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011488 |  | PASS | step 1: test_data/TD-TC-011488.step1.purchase.json; step 2: test_data/TD-TC-011488.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011489 |  | PASS | step 1: test_data/TD-TC-011489.step1.purchase.json; step 2: test_data/TD-TC-011489.step2.timeout-reversal.json; step 3: test_data/TD-TC-011489.step3.timeout-reversal.json; step 4: test_data/TD-TC-011489.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011490 |  | PASS | step 1: test_data/TD-TC-011490.step1.purchase.json; step 2: test_data/TD-TC-011490.step2.reversal.json; step 3: test_data/TD-TC-011490.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011491 |  | PASS | step 1: test_data/TD-TC-011491.step1.purchase.json; step 2: test_data/TD-TC-011491.step2.timeout-reversal.json; step 3: test_data/TD-TC-011491.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011492 |  | PASS | step 1: test_data/TD-TC-011492.step1.purchase.json; step 2: test_data/TD-TC-011492.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011495 |  | PASS | test_data/TD-TC-011495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011362 |  | PASS | test_data/TD-TC-011362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011374 |  | PASS | test_data/TD-TC-011374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011375 |  | PASS | test_data/TD-TC-011375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011378 |  | PASS | test_data/TD-TC-011378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011379 |  | PASS | test_data/TD-TC-011379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011381 |  | PASS | step 1: test_data/TD-TC-011381.step1.purchase.json; step 2: test_data/TD-TC-011381.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011382 |  | PASS | step 1: test_data/TD-TC-011382.step1.purchase.json; step 2: test_data/TD-TC-011382.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011383 |  | PASS | step 1: test_data/TD-TC-011383.step1.purchase.json; step 2: test_data/TD-TC-011383.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011384 |  | PASS | step 1: test_data/TD-TC-011384.step1.purchase.json; step 2: test_data/TD-TC-011384.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011385 |  | PASS | step 1: test_data/TD-TC-011385.step1.purchase.json; step 2: test_data/TD-TC-011385.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011386 |  | PASS | step 1: test_data/TD-TC-011386.step1.purchase.json; step 2: test_data/TD-TC-011386.step2.timeout-reversal.json; step 3: test_data/TD-TC-011386.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011387 |  | PASS | step 1: test_data/TD-TC-011387.step1.purchase.json; step 2: test_data/TD-TC-011387.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011388 |  | PASS | step 1: test_data/TD-TC-011388.step1.purchase.json; step 2: test_data/TD-TC-011388.step2.timeout-reversal.json; step 3: test_data/TD-TC-011388.step3.timeout-reversal.json; step 4: test_data/TD-TC-011388.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011389 |  | PASS | step 1: test_data/TD-TC-011389.step1.purchase.json; step 2: test_data/TD-TC-011389.step2.reversal.json; step 3: test_data/TD-TC-011389.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011390 |  | PASS | step 1: test_data/TD-TC-011390.step1.purchase.json; step 2: test_data/TD-TC-011390.step2.timeout-reversal.json; step 3: test_data/TD-TC-011390.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011391 |  | PASS | step 1: test_data/TD-TC-011391.step1.purchase.json; step 2: test_data/TD-TC-011391.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011396 |  | PASS | test_data/TD-TC-011396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011397 |  | PASS | test_data/TD-TC-011397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011398 |  | PASS | test_data/TD-TC-011398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011399 |  | PASS | test_data/TD-TC-011399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011400 |  | PASS | test_data/TD-TC-011400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011401 |  | PASS | test_data/TD-TC-011401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011402 |  | PASS | test_data/TD-TC-011402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011434 |  | PASS | test_data/TD-TC-011434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011445 |  | PASS | test_data/TD-TC-011445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011446 |  | PASS | test_data/TD-TC-011446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011449 |  | PASS | test_data/TD-TC-011449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011450 |  | PASS | test_data/TD-TC-011450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011451 |  | PASS | step 1: test_data/TD-TC-011451.step1.purchase.json; step 2: test_data/TD-TC-011451.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011452 |  | PASS | step 1: test_data/TD-TC-011452.step1.purchase.json; step 2: test_data/TD-TC-011452.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011453 |  | PASS | step 1: test_data/TD-TC-011453.step1.purchase.json; step 2: test_data/TD-TC-011453.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011454 |  | PASS | step 1: test_data/TD-TC-011454.step1.purchase.json; step 2: test_data/TD-TC-011454.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011455 |  | PASS | step 1: test_data/TD-TC-011455.step1.purchase.json; step 2: test_data/TD-TC-011455.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011456 |  | PASS | step 1: test_data/TD-TC-011456.step1.purchase.json; step 2: test_data/TD-TC-011456.step2.timeout-reversal.json; step 3: test_data/TD-TC-011456.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011457 |  | PASS | step 1: test_data/TD-TC-011457.step1.purchase.json; step 2: test_data/TD-TC-011457.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011458 |  | PASS | step 1: test_data/TD-TC-011458.step1.purchase.json; step 2: test_data/TD-TC-011458.step2.timeout-reversal.json; step 3: test_data/TD-TC-011458.step3.timeout-reversal.json; step 4: test_data/TD-TC-011458.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011459 |  | PASS | step 1: test_data/TD-TC-011459.step1.purchase.json; step 2: test_data/TD-TC-011459.step2.reversal.json; step 3: test_data/TD-TC-011459.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011460 |  | PASS | step 1: test_data/TD-TC-011460.step1.purchase.json; step 2: test_data/TD-TC-011460.step2.timeout-reversal.json; step 3: test_data/TD-TC-011460.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011461 |  | PASS | step 1: test_data/TD-TC-011461.step1.purchase.json; step 2: test_data/TD-TC-011461.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL | business_scenario | request | TC-011464 |  | PASS | test_data/TD-TC-011464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FCD573AA | BUYPASS ATL105 First Data Loyalty solutions Loyalty | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-FCD573AA — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 First Data Loyalty solutions Loyalty
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011500** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe — TC-011500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011500.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011501** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe — TC-011501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011501.step1.loyalty-advice.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `108.SegmentLength = 120` (spec_derived, pNone)
    - Step 1 (loyalty_advice, Loyalty Advice Function): `test_data/TD-TC-011501.step1.loyalty-advice.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011501.step2.totals.json`
  - **TC-011502** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe — TC-011502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011502.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011507** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device — TC-011507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011507.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011508** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device — TC-011508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011508.step1.loyalty-advice.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `108.SegmentLength = 120` (spec_derived, pNone)
    - Step 1 (loyalty_advice, Loyalty Advice Function): `test_data/TD-TC-011508.step1.loyalty-advice.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011508.step2.totals.json`
  - **TC-011509** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device — TC-011509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011509.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011497** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe — TC-011497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011497.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011498** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe — TC-011498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011498.step1.loyalty-advice.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `108.SegmentLength = 120` (spec_derived, pNone)
    - Step 1 (loyalty_advice, Loyalty Advice Function): `test_data/TD-TC-011498.step1.loyalty-advice.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011498.step2.totals.json`
  - **TC-011499** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe — TC-011499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011499.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011503** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed — TC-011503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011503.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011505** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed — TC-011505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011505.step1.loyalty-advice.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `108.SegmentLength = 120` (spec_derived, pNone)
    - Step 1 (loyalty_advice, Loyalty Advice Function): `test_data/TD-TC-011505.step1.loyalty-advice.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011505.step2.totals.json`
  - **TC-011506** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed — TC-011506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011506.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = V040` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-LOYALTY_ADVICE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011403** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011403.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011414** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011414.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011415** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011415.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011418** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011418.json` — 3 segments, 34 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011419** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011419.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011419.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011419.step2.reversal.json`
  - **TC-011420** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011420.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011420.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011420.step2.timeout-reversal.json`
  - **TC-011421** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011421.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011421.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011421.step2.void.json`
  - **TC-011422** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011422.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011422.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011422.step2.timeout-reversal.json`
  - **TC-011423** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011423.step1.purchase.json` — 3 segments, 57 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011423.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011423.step2.split-tender.json`
  - **TC-011424** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011424.step1.purchase.json` — 3 segments, 87 elements (45 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011424.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011424.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-011424.step3.purchase.json`
  - **TC-011425** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011425.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011425.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011425.step2.timeout-reversal.json`
  - **TC-011426** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011426.step1.purchase.json` — 3 segments, 116 elements (60 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011426.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011426.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011426.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011426.step4.timeout-reversal.json`
  - **TC-011427** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011427.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011427.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011427.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011427.step3.totals.json`
  - **TC-011428** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011428.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011428.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011428.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011428.step3.totals.json`
  - **TC-011429** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011429.step1.purchase.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011429.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011429.step2.totals.json`
  - **TC-011432** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe — TC-011432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011432.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011466** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011466.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011477** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011477.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011478** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011478.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011481** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011481.json` — 3 segments, 34 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011482** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011482.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011482.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011482.step2.reversal.json`
  - **TC-011483** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011483.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011483.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011483.step2.timeout-reversal.json`
  - **TC-011484** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011484.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011484.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011484.step2.void.json`
  - **TC-011485** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011485.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011485.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011485.step2.timeout-reversal.json`
  - **TC-011486** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011486.step1.purchase.json` — 3 segments, 57 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011486.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011486.step2.split-tender.json`
  - **TC-011487** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011487.step1.purchase.json` — 3 segments, 87 elements (45 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011487.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011487.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-011487.step3.purchase.json`
  - **TC-011488** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011488.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011488.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011488.step2.timeout-reversal.json`
  - **TC-011489** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011489.step1.purchase.json` — 3 segments, 116 elements (60 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011489.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011489.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011489.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011489.step4.timeout-reversal.json`
  - **TC-011490** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011490.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011490.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011490.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011490.step3.totals.json`
  - **TC-011491** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011491.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011491.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011491.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011491.step3.totals.json`
  - **TC-011492** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011492.step1.purchase.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011492.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011492.step2.totals.json`
  - **TC-011495** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device — TC-011495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011495.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011362** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011362.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011374** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011374.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011375** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011375.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011378** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011378.json` — 3 segments, 34 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011379** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011379.json` — 3 segments, 29 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011381** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011381.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011381.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011381.step2.reversal.json`
  - **TC-011382** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011382.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011382.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011382.step2.timeout-reversal.json`
  - **TC-011383** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011383.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011383.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011383.step2.void.json`
  - **TC-011384** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011384.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011384.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011384.step2.timeout-reversal.json`
  - **TC-011385** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011385.step1.purchase.json` — 3 segments, 57 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011385.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011385.step2.split-tender.json`
  - **TC-011386** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011386.step1.purchase.json` — 3 segments, 87 elements (45 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011386.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011386.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-011386.step3.purchase.json`
  - **TC-011387** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011387.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011387.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011387.step2.timeout-reversal.json`
  - **TC-011388** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011388.step1.purchase.json` — 3 segments, 116 elements (60 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011388.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011388.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011388.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011388.step4.timeout-reversal.json`
  - **TC-011389** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011389.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011389.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011389.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011389.step3.totals.json`
  - **TC-011390** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011390.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011390.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011390.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011390.step3.totals.json`
  - **TC-011391** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011391.step1.purchase.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011391.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011391.step2.totals.json`
  - **TC-011396** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011396.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011397** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011397.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011398** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011398.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011399** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011399.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011400** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011400.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011401** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011401.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011402** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe — TC-011402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011402.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A040` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011434** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011434.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011445** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011445.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011446** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011446.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011449** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011449.json` — 3 segments, 34 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011450** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011450.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011451** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011451.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011451.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011451.step2.reversal.json`
  - **TC-011452** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011452.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011452.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011452.step2.timeout-reversal.json`
  - **TC-011453** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011453.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011453.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011453.step2.void.json`
  - **TC-011454** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011454.step1.purchase.json` — 3 segments, 58 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011454.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011454.step2.timeout-reversal.json`
  - **TC-011455** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011455.step1.purchase.json` — 3 segments, 57 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011455.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011455.step2.split-tender.json`
  - **TC-011456** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011456.step1.purchase.json` — 3 segments, 87 elements (45 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011456.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011456.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-011456.step3.purchase.json`
  - **TC-011457** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011457.step1.purchase.json` — 3 segments, 58 elements (30 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011457.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011457.step2.timeout-reversal.json`
  - **TC-011458** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011458.step1.purchase.json` — 3 segments, 116 elements (60 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011458.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011458.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011458.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011458.step4.timeout-reversal.json`
  - **TC-011459** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011459.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011459.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011459.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011459.step3.totals.json`
  - **TC-011460** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011460.step1.purchase.json` — 4 segments, 75 elements (40 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011460.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011460.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011460.step3.totals.json`
  - **TC-011461** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011461.step1.purchase.json` — 4 segments, 46 elements (25 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011461.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011461.step2.totals.json`
  - **TC-011464** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed — TC-011464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011464.json` — 3 segments, 29 elements (16 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0040` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
