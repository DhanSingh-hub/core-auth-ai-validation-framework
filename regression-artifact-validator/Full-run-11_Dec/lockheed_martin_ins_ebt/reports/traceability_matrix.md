# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-eaf3c0f2cf` · Filter `full-atl105` · Selection `{"network": ["LOCKHEED_MARTIN_INS"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:04:29.438900+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:04:30.788574+00:00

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
| Total scenarios / test cases | 84 / 148 |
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
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020505 |  | PASS | test_data/TD-TC-020505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020506 |  | PASS | test_data/TD-TC-020506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020507 |  | PASS | step 1: test_data/TD-TC-020507.step1.balance-inquiry.json; step 2: test_data/TD-TC-020507.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020508 |  | PASS | test_data/TD-TC-020508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020513 |  | PASS | test_data/TD-TC-020513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020514 |  | PASS | test_data/TD-TC-020514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020515 |  | PASS | step 1: test_data/TD-TC-020515.step1.balance-inquiry.json; step 2: test_data/TD-TC-020515.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020516 |  | PASS | test_data/TD-TC-020516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020501 |  | PASS | test_data/TD-TC-020501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020502 |  | PASS | test_data/TD-TC-020502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020503 |  | PASS | step 1: test_data/TD-TC-020503.step1.balance-inquiry.json; step 2: test_data/TD-TC-020503.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020509 |  | PASS | test_data/TD-TC-020509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020510 |  | PASS | test_data/TD-TC-020510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020511 |  | PASS | step 1: test_data/TD-TC-020511.step1.balance-inquiry.json; step 2: test_data/TD-TC-020511.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020512 |  | PASS | test_data/TD-TC-020512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020376 |  | PASS | test_data/TD-TC-020376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020377 |  | PASS | test_data/TD-TC-020377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020379 |  | PASS | test_data/TD-TC-020379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020380 |  | PASS | test_data/TD-TC-020380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020381 |  | PASS | test_data/TD-TC-020381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020383 |  | PASS | test_data/TD-TC-020383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020384 |  | PASS | test_data/TD-TC-020384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020388 |  | PASS | test_data/TD-TC-020388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020389 |  | PASS | test_data/TD-TC-020389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020390 |  | PASS | test_data/TD-TC-020390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020391 |  | PASS | test_data/TD-TC-020391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020393 |  | PASS | step 1: test_data/TD-TC-020393.step1.purchase.json; step 2: test_data/TD-TC-020393.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020394 |  | PASS | step 1: test_data/TD-TC-020394.step1.purchase.json; step 2: test_data/TD-TC-020394.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020395 |  | PASS | step 1: test_data/TD-TC-020395.step1.purchase.json; step 2: test_data/TD-TC-020395.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020396 |  | PASS | step 1: test_data/TD-TC-020396.step1.purchase.json; step 2: test_data/TD-TC-020396.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020397 |  | PASS | step 1: test_data/TD-TC-020397.step1.purchase.json; step 2: test_data/TD-TC-020397.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020398 |  | PASS | step 1: test_data/TD-TC-020398.step1.purchase.json; step 2: test_data/TD-TC-020398.step2.timeout-reversal.json; step 3: test_data/TD-TC-020398.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020399 |  | PASS | step 1: test_data/TD-TC-020399.step1.purchase.json; step 2: test_data/TD-TC-020399.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020400 |  | PASS | step 1: test_data/TD-TC-020400.step1.purchase.json; step 2: test_data/TD-TC-020400.step2.timeout-reversal.json; step 3: test_data/TD-TC-020400.step3.timeout-reversal.json; step 4: test_data/TD-TC-020400.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020401 |  | PASS | step 1: test_data/TD-TC-020401.step1.purchase.json; step 2: test_data/TD-TC-020401.step2.reversal.json; step 3: test_data/TD-TC-020401.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020402 |  | PASS | step 1: test_data/TD-TC-020402.step1.purchase.json; step 2: test_data/TD-TC-020402.step2.timeout-reversal.json; step 3: test_data/TD-TC-020402.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020403 |  | PASS | step 1: test_data/TD-TC-020403.step1.purchase.json; step 2: test_data/TD-TC-020403.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020405 |  | PASS | test_data/TD-TC-020405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020406 |  | PASS | test_data/TD-TC-020406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020408 |  | PASS | test_data/TD-TC-020408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020443 |  | PASS | test_data/TD-TC-020443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020444 |  | PASS | test_data/TD-TC-020444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020446 |  | PASS | test_data/TD-TC-020446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020447 |  | PASS | test_data/TD-TC-020447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020448 |  | PASS | test_data/TD-TC-020448.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020450 |  | PASS | test_data/TD-TC-020450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020451 |  | PASS | test_data/TD-TC-020451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020455 |  | PASS | test_data/TD-TC-020455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020456 |  | PASS | test_data/TD-TC-020456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020457 |  | PASS | test_data/TD-TC-020457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020458 |  | PASS | test_data/TD-TC-020458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020460 |  | PASS | test_data/TD-TC-020460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020461 |  | PASS | step 1: test_data/TD-TC-020461.step1.purchase.json; step 2: test_data/TD-TC-020461.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020462 |  | PASS | step 1: test_data/TD-TC-020462.step1.purchase.json; step 2: test_data/TD-TC-020462.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020463 |  | PASS | step 1: test_data/TD-TC-020463.step1.purchase.json; step 2: test_data/TD-TC-020463.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020464 |  | PASS | step 1: test_data/TD-TC-020464.step1.purchase.json; step 2: test_data/TD-TC-020464.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020465 |  | PASS | step 1: test_data/TD-TC-020465.step1.purchase.json; step 2: test_data/TD-TC-020465.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020466 |  | PASS | step 1: test_data/TD-TC-020466.step1.purchase.json; step 2: test_data/TD-TC-020466.step2.timeout-reversal.json; step 3: test_data/TD-TC-020466.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020467 |  | PASS | step 1: test_data/TD-TC-020467.step1.purchase.json; step 2: test_data/TD-TC-020467.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020468 |  | PASS | step 1: test_data/TD-TC-020468.step1.purchase.json; step 2: test_data/TD-TC-020468.step2.timeout-reversal.json; step 3: test_data/TD-TC-020468.step3.timeout-reversal.json; step 4: test_data/TD-TC-020468.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020469 |  | PASS | step 1: test_data/TD-TC-020469.step1.purchase.json; step 2: test_data/TD-TC-020469.step2.reversal.json; step 3: test_data/TD-TC-020469.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020470 |  | PASS | step 1: test_data/TD-TC-020470.step1.purchase.json; step 2: test_data/TD-TC-020470.step2.timeout-reversal.json; step 3: test_data/TD-TC-020470.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020471 |  | PASS | step 1: test_data/TD-TC-020471.step1.purchase.json; step 2: test_data/TD-TC-020471.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020473 |  | PASS | test_data/TD-TC-020473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020474 |  | PASS | test_data/TD-TC-020474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020476 |  | PASS | test_data/TD-TC-020476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020335 |  | PASS | test_data/TD-TC-020335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020336 |  | PASS | test_data/TD-TC-020336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020338 |  | PASS | test_data/TD-TC-020338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020339 |  | PASS | test_data/TD-TC-020339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020340 |  | PASS | test_data/TD-TC-020340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020342 |  | PASS | test_data/TD-TC-020342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020343 |  | PASS | test_data/TD-TC-020343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020347 |  | PASS | test_data/TD-TC-020347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020348 |  | PASS | test_data/TD-TC-020348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020349 |  | PASS | test_data/TD-TC-020349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020350 |  | PASS | test_data/TD-TC-020350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020351 |  | PASS | test_data/TD-TC-020351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020353 |  | PASS | test_data/TD-TC-020353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020354 |  | PASS | test_data/TD-TC-020354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020355 |  | PASS | step 1: test_data/TD-TC-020355.step1.purchase.json; step 2: test_data/TD-TC-020355.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020356 |  | PASS | step 1: test_data/TD-TC-020356.step1.purchase.json; step 2: test_data/TD-TC-020356.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020357 |  | PASS | step 1: test_data/TD-TC-020357.step1.purchase.json; step 2: test_data/TD-TC-020357.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020358 |  | PASS | step 1: test_data/TD-TC-020358.step1.purchase.json; step 2: test_data/TD-TC-020358.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020359 |  | PASS | step 1: test_data/TD-TC-020359.step1.purchase.json; step 2: test_data/TD-TC-020359.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020360 |  | PASS | step 1: test_data/TD-TC-020360.step1.purchase.json; step 2: test_data/TD-TC-020360.step2.timeout-reversal.json; step 3: test_data/TD-TC-020360.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020361 |  | PASS | step 1: test_data/TD-TC-020361.step1.purchase.json; step 2: test_data/TD-TC-020361.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020362 |  | PASS | step 1: test_data/TD-TC-020362.step1.purchase.json; step 2: test_data/TD-TC-020362.step2.timeout-reversal.json; step 3: test_data/TD-TC-020362.step3.timeout-reversal.json; step 4: test_data/TD-TC-020362.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020363 |  | PASS | step 1: test_data/TD-TC-020363.step1.purchase.json; step 2: test_data/TD-TC-020363.step2.reversal.json; step 3: test_data/TD-TC-020363.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020364 |  | PASS | step 1: test_data/TD-TC-020364.step1.purchase.json; step 2: test_data/TD-TC-020364.step2.timeout-reversal.json; step 3: test_data/TD-TC-020364.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020365 |  | PASS | step 1: test_data/TD-TC-020365.step1.purchase.json; step 2: test_data/TD-TC-020365.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020368 |  | PASS | test_data/TD-TC-020368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020370 |  | PASS | test_data/TD-TC-020370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020371 |  | PASS | test_data/TD-TC-020371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020372 |  | PASS | test_data/TD-TC-020372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020373 |  | PASS | test_data/TD-TC-020373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020374 |  | PASS | test_data/TD-TC-020374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020375 |  | PASS | test_data/TD-TC-020375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020409 |  | PASS | test_data/TD-TC-020409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020410 |  | PASS | test_data/TD-TC-020410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020412 |  | PASS | test_data/TD-TC-020412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020413 |  | PASS | test_data/TD-TC-020413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020414 |  | PASS | test_data/TD-TC-020414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020416 |  | PASS | test_data/TD-TC-020416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020417 |  | PASS | test_data/TD-TC-020417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020421 |  | PASS | test_data/TD-TC-020421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020422 |  | PASS | test_data/TD-TC-020422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020423 |  | PASS | test_data/TD-TC-020423.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020424 |  | PASS | test_data/TD-TC-020424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020426 |  | PASS | test_data/TD-TC-020426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020427 |  | PASS | step 1: test_data/TD-TC-020427.step1.purchase.json; step 2: test_data/TD-TC-020427.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020428 |  | PASS | step 1: test_data/TD-TC-020428.step1.purchase.json; step 2: test_data/TD-TC-020428.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020429 |  | PASS | step 1: test_data/TD-TC-020429.step1.purchase.json; step 2: test_data/TD-TC-020429.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020430 |  | PASS | step 1: test_data/TD-TC-020430.step1.purchase.json; step 2: test_data/TD-TC-020430.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020431 |  | PASS | step 1: test_data/TD-TC-020431.step1.purchase.json; step 2: test_data/TD-TC-020431.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020432 |  | PASS | step 1: test_data/TD-TC-020432.step1.purchase.json; step 2: test_data/TD-TC-020432.step2.timeout-reversal.json; step 3: test_data/TD-TC-020432.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020433 |  | PASS | step 1: test_data/TD-TC-020433.step1.purchase.json; step 2: test_data/TD-TC-020433.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020434 |  | PASS | step 1: test_data/TD-TC-020434.step1.purchase.json; step 2: test_data/TD-TC-020434.step2.timeout-reversal.json; step 3: test_data/TD-TC-020434.step3.timeout-reversal.json; step 4: test_data/TD-TC-020434.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020435 |  | PASS | step 1: test_data/TD-TC-020435.step1.purchase.json; step 2: test_data/TD-TC-020435.step2.reversal.json; step 3: test_data/TD-TC-020435.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020436 |  | PASS | step 1: test_data/TD-TC-020436.step1.purchase.json; step 2: test_data/TD-TC-020436.step2.timeout-reversal.json; step 3: test_data/TD-TC-020436.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020437 |  | PASS | step 1: test_data/TD-TC-020437.step1.purchase.json; step 2: test_data/TD-TC-020437.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020439 |  | PASS | test_data/TD-TC-020439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020440 |  | PASS | test_data/TD-TC-020440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL | business_scenario | request | TC-020442 |  | PASS | test_data/TD-TC-020442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020483 |  | PASS | test_data/TD-TC-020483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020484 |  | PASS | test_data/TD-TC-020484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020485 |  | PASS | step 1: test_data/TD-TC-020485.step1.return.json; step 2: test_data/TD-TC-020485.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020486 |  | PASS | step 1: test_data/TD-TC-020486.step1.return.json; step 2: test_data/TD-TC-020486.step2.void-return.json; step 3: test_data/TD-TC-020486.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020487 |  | PASS | step 1: test_data/TD-TC-020487.step1.return.json; step 2: test_data/TD-TC-020487.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020488 |  | PASS | test_data/TD-TC-020488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020495 |  | PASS | test_data/TD-TC-020495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020496 |  | PASS | test_data/TD-TC-020496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020497 |  | PASS | step 1: test_data/TD-TC-020497.step1.return.json; step 2: test_data/TD-TC-020497.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020498 |  | PASS | step 1: test_data/TD-TC-020498.step1.return.json; step 2: test_data/TD-TC-020498.step2.void-return.json; step 3: test_data/TD-TC-020498.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020499 |  | PASS | step 1: test_data/TD-TC-020499.step1.return.json; step 2: test_data/TD-TC-020499.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020500 |  | PASS | test_data/TD-TC-020500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020517 |  | PASS | test_data/TD-TC-020517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE | business_scenario | request | TC-020477 |  | PASS | test_data/TD-TC-020477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE | business_scenario | request | TC-020478 |  | PASS | test_data/TD-TC-020478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE | business_scenario | request | TC-020479 |  | PASS | step 1: test_data/TD-TC-020479.step1.return.json; step 2: test_data/TD-TC-020479.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE | business_scenario | request | TC-020480 |  | PASS | step 1: test_data/TD-TC-020480.step1.return.json; step 2: test_data/TD-TC-020480.step2.void-return.json; step 3: test_data/TD-TC-020480.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE | business_scenario | request | TC-020481 |  | PASS | step 1: test_data/TD-TC-020481.step1.return.json; step 2: test_data/TD-TC-020481.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL | business_scenario | request | TC-020489 |  | PASS | test_data/TD-TC-020489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL | business_scenario | request | TC-020490 |  | PASS | test_data/TD-TC-020490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL | business_scenario | request | TC-020491 |  | PASS | step 1: test_data/TD-TC-020491.step1.return.json; step 2: test_data/TD-TC-020491.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL | business_scenario | request | TC-020492 |  | PASS | step 1: test_data/TD-TC-020492.step1.return.json; step 2: test_data/TD-TC-020492.step2.void-return.json; step 3: test_data/TD-TC-020492.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL | business_scenario | request | TC-020493 |  | PASS | step 1: test_data/TD-TC-020493.step1.return.json; step 2: test_data/TD-TC-020493.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL | business_scenario | request | TC-020494 |  | PASS | test_data/TD-TC-020494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9B4919F9 | BUYPASS ATL105 Lockheed Martin INS EBT | TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-9B4919F9 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Lockheed Martin INS EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020505** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020505.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020506** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020507** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020507.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020507.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020507.step2.totals.json`
  - **TC-020508** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020508.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020513** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020514** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020514.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020515** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020515.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020515.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020515.step2.totals.json`
  - **TC-020516** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020516.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020501** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe — TC-020501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020501.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020502** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe — TC-020502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020502.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020503** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe — TC-020503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020503.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020503.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020503.step2.totals.json`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020509** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed — TC-020509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020509.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020510** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed — TC-020510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020510.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020511** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed — TC-020511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020511.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020511.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020511.step2.totals.json`
  - **TC-020512** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed — TC-020512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020512.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020376** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020376.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020377** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020379** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020379.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020380** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020380.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020381** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020381.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020383** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020383.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020384** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020384.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020388** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020388.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020389** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020389.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020390** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020390.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020391** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020391.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020393** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020393.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020393.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020393.step2.reversal.json`
  - **TC-020394** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020394.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020394.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020394.step2.timeout-reversal.json`
  - **TC-020395** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020395.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020395.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020395.step2.void.json`
  - **TC-020396** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020396.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020396.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020396.step2.timeout-reversal.json`
  - **TC-020397** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020397.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020397.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020397.step2.split-tender.json`
  - **TC-020398** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020398.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020398.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020398.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020398.step3.purchase.json`
  - **TC-020399** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020399.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020399.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020399.step2.timeout-reversal.json`
  - **TC-020400** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020400.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020400.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020400.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020400.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020400.step4.timeout-reversal.json`
  - **TC-020401** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020401.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020401.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020401.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020401.step3.totals.json`
  - **TC-020402** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020402.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020402.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020402.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020402.step3.totals.json`
  - **TC-020403** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020403.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020403.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020403.step2.totals.json`
  - **TC-020405** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020405.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020406** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020406.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020408** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020408.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020443** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020443.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020444** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020444.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020446** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020446.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020447** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020447.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020448** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020448.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020450** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020450.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020451** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020451.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020455** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020455.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020456** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020456.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020457** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020457.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020458** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020458.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020460** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020460.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020461** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020461.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020461.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020461.step2.reversal.json`
  - **TC-020462** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020462.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020462.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020462.step2.timeout-reversal.json`
  - **TC-020463** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020463.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020463.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020463.step2.void.json`
  - **TC-020464** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020464.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020464.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020464.step2.timeout-reversal.json`
  - **TC-020465** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020465.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020465.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020465.step2.split-tender.json`
  - **TC-020466** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020466.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020466.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020466.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020466.step3.purchase.json`
  - **TC-020467** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020467.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020467.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020467.step2.timeout-reversal.json`
  - **TC-020468** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020468.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020468.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020468.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020468.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020468.step4.timeout-reversal.json`
  - **TC-020469** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020469.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020469.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020469.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020469.step3.totals.json`
  - **TC-020470** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020470.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020470.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020470.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020470.step3.totals.json`
  - **TC-020471** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020471.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020471.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020471.step2.totals.json`
  - **TC-020473** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020473.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020474** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020474.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020476** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020476.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020335** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020335.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020336** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020336.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020338** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020338.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020339** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020339.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020340** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020340.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020342** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020342.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020343** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020343.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020347** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020347.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020348** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020348.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020349** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020349.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020350** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020350.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020351** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020351.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020353** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020353.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020354** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020354.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020355** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020355.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020355.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020355.step2.reversal.json`
  - **TC-020356** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020356.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020356.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020356.step2.timeout-reversal.json`
  - **TC-020357** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020357.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020357.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020357.step2.void.json`
  - **TC-020358** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020358.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020358.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020358.step2.timeout-reversal.json`
  - **TC-020359** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020359.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020359.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020359.step2.split-tender.json`
  - **TC-020360** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020360.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020360.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020360.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020360.step3.purchase.json`
  - **TC-020361** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020361.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020361.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020361.step2.timeout-reversal.json`
  - **TC-020362** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020362.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020362.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020362.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020362.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020362.step4.timeout-reversal.json`
  - **TC-020363** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020363.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020363.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020363.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020363.step3.totals.json`
  - **TC-020364** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020364.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020364.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020364.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020364.step3.totals.json`
  - **TC-020365** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020365.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020365.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020365.step2.totals.json`
  - **TC-020368** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020368.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020370** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020370.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020371** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020371.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020372** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020372.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020373** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020373.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020374** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020374.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020375** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe — TC-020375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020375.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020409** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020409.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020410** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020410.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020412** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020412.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020413** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020413.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020414** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020414.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020416** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020416.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020417** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020417.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020421** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020421.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020422** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020422.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020423** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020423.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020424** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020424.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020426** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020426.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020427** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020427.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020427.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020427.step2.reversal.json`
  - **TC-020428** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020428.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020428.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020428.step2.timeout-reversal.json`
  - **TC-020429** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020429.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020429.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020429.step2.void.json`
  - **TC-020430** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020430.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020430.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020430.step2.timeout-reversal.json`
  - **TC-020431** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020431.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020431.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020431.step2.split-tender.json`
  - **TC-020432** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020432.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020432.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020432.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020432.step3.purchase.json`
  - **TC-020433** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020433.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020433.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020433.step2.timeout-reversal.json`
  - **TC-020434** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020434.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020434.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020434.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020434.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020434.step4.timeout-reversal.json`
  - **TC-020435** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020435.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020435.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020435.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020435.step3.totals.json`
  - **TC-020436** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020436.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020436.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020436.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020436.step3.totals.json`
  - **TC-020437** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020437.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020437.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020437.step2.totals.json`
  - **TC-020439** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020439.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020440** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020440.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020442** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed — TC-020442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020442.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020483** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe — TC-020483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020483.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020484** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe — TC-020484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020484.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020485** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe — TC-020485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020485.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020485.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020485.step2.void-return.json`
  - **TC-020486** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe — TC-020486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020486.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020486.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020486.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020486.step3.totals.json`
  - **TC-020487** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe — TC-020487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020487.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020487.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020487.step2.totals.json`
  - **TC-020488** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe — TC-020488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020488.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020495** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020495.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020496** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020496.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020497** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020497.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020497.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020497.step2.void-return.json`
  - **TC-020498** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020498.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020498.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020498.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020498.step3.totals.json`
  - **TC-020499** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020499.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020499.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020499.step2.totals.json`
  - **TC-020500** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020500.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020517** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020517.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020477** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe — TC-020477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020477.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020478** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe — TC-020478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020478.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020479** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe — TC-020479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020479.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020479.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020479.step2.void-return.json`
  - **TC-020480** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe — TC-020480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020480.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020480.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020480.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020480.step3.totals.json`
  - **TC-020481** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe — TC-020481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020481.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020481.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020481.step2.totals.json`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020489** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed — TC-020489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020489.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020490** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed — TC-020490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020490.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020491** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed — TC-020491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020491.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020491.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020491.step2.void-return.json`
  - **TC-020492** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed — TC-020492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020492.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020492.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020492.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020492.step3.totals.json`
  - **TC-020493** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed — TC-020493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020493.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020493.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020493.step2.totals.json`
  - **TC-020494** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed — TC-020494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020494.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-LOCKHEED_MARTIN_INS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Lockheed Martin INS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
