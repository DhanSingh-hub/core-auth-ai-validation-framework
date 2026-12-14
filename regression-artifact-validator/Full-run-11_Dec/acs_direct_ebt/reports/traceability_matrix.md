# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-29f69d1daa` · Filter `full-atl105` · Selection `{"network": ["ACS_DIRECT"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:20:24.395170+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:20:25.767020+00:00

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
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022616 |  | PASS | test_data/TD-TC-022616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022617 |  | PASS | test_data/TD-TC-022617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022618 |  | PASS | step 1: test_data/TD-TC-022618.step1.balance-inquiry.json; step 2: test_data/TD-TC-022618.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022619 |  | PASS | test_data/TD-TC-022619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022624 |  | PASS | test_data/TD-TC-022624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022625 |  | PASS | test_data/TD-TC-022625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022626 |  | PASS | step 1: test_data/TD-TC-022626.step1.balance-inquiry.json; step 2: test_data/TD-TC-022626.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-022627 |  | PASS | test_data/TD-TC-022627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-022612 |  | PASS | test_data/TD-TC-022612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-022613 |  | PASS | test_data/TD-TC-022613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-022614 |  | PASS | step 1: test_data/TD-TC-022614.step1.balance-inquiry.json; step 2: test_data/TD-TC-022614.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022620 |  | PASS | test_data/TD-TC-022620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022621 |  | PASS | test_data/TD-TC-022621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022622 |  | PASS | step 1: test_data/TD-TC-022622.step1.balance-inquiry.json; step 2: test_data/TD-TC-022622.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-022623 |  | PASS | test_data/TD-TC-022623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022487 |  | PASS | test_data/TD-TC-022487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022488 |  | PASS | test_data/TD-TC-022488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022490 |  | PASS | test_data/TD-TC-022490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022491 |  | PASS | test_data/TD-TC-022491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022492 |  | PASS | test_data/TD-TC-022492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022494 |  | PASS | test_data/TD-TC-022494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022495 |  | PASS | test_data/TD-TC-022495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022499 |  | PASS | test_data/TD-TC-022499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022500 |  | PASS | test_data/TD-TC-022500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022501 |  | PASS | test_data/TD-TC-022501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022502 |  | PASS | test_data/TD-TC-022502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022504 |  | PASS | step 1: test_data/TD-TC-022504.step1.purchase.json; step 2: test_data/TD-TC-022504.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022505 |  | PASS | step 1: test_data/TD-TC-022505.step1.purchase.json; step 2: test_data/TD-TC-022505.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022506 |  | PASS | step 1: test_data/TD-TC-022506.step1.purchase.json; step 2: test_data/TD-TC-022506.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022507 |  | PASS | step 1: test_data/TD-TC-022507.step1.purchase.json; step 2: test_data/TD-TC-022507.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022508 |  | PASS | step 1: test_data/TD-TC-022508.step1.purchase.json; step 2: test_data/TD-TC-022508.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022509 |  | PASS | step 1: test_data/TD-TC-022509.step1.purchase.json; step 2: test_data/TD-TC-022509.step2.timeout-reversal.json; step 3: test_data/TD-TC-022509.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022510 |  | PASS | step 1: test_data/TD-TC-022510.step1.purchase.json; step 2: test_data/TD-TC-022510.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022511 |  | PASS | step 1: test_data/TD-TC-022511.step1.purchase.json; step 2: test_data/TD-TC-022511.step2.timeout-reversal.json; step 3: test_data/TD-TC-022511.step3.timeout-reversal.json; step 4: test_data/TD-TC-022511.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022512 |  | PASS | step 1: test_data/TD-TC-022512.step1.purchase.json; step 2: test_data/TD-TC-022512.step2.reversal.json; step 3: test_data/TD-TC-022512.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022513 |  | PASS | step 1: test_data/TD-TC-022513.step1.purchase.json; step 2: test_data/TD-TC-022513.step2.timeout-reversal.json; step 3: test_data/TD-TC-022513.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022514 |  | PASS | step 1: test_data/TD-TC-022514.step1.purchase.json; step 2: test_data/TD-TC-022514.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022516 |  | PASS | test_data/TD-TC-022516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022517 |  | PASS | test_data/TD-TC-022517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022519 |  | PASS | test_data/TD-TC-022519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022554 |  | PASS | test_data/TD-TC-022554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022555 |  | PASS | test_data/TD-TC-022555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022557 |  | PASS | test_data/TD-TC-022557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022558 |  | PASS | test_data/TD-TC-022558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022559 |  | PASS | test_data/TD-TC-022559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022561 |  | PASS | test_data/TD-TC-022561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022562 |  | PASS | test_data/TD-TC-022562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022566 |  | PASS | test_data/TD-TC-022566.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022567 |  | PASS | test_data/TD-TC-022567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022568 |  | PASS | test_data/TD-TC-022568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022569 |  | PASS | test_data/TD-TC-022569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022571 |  | PASS | test_data/TD-TC-022571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022572 |  | PASS | step 1: test_data/TD-TC-022572.step1.purchase.json; step 2: test_data/TD-TC-022572.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022573 |  | PASS | step 1: test_data/TD-TC-022573.step1.purchase.json; step 2: test_data/TD-TC-022573.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022574 |  | PASS | step 1: test_data/TD-TC-022574.step1.purchase.json; step 2: test_data/TD-TC-022574.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022575 |  | PASS | step 1: test_data/TD-TC-022575.step1.purchase.json; step 2: test_data/TD-TC-022575.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022576 |  | PASS | step 1: test_data/TD-TC-022576.step1.purchase.json; step 2: test_data/TD-TC-022576.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022577 |  | PASS | step 1: test_data/TD-TC-022577.step1.purchase.json; step 2: test_data/TD-TC-022577.step2.timeout-reversal.json; step 3: test_data/TD-TC-022577.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022578 |  | PASS | step 1: test_data/TD-TC-022578.step1.purchase.json; step 2: test_data/TD-TC-022578.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022579 |  | PASS | step 1: test_data/TD-TC-022579.step1.purchase.json; step 2: test_data/TD-TC-022579.step2.timeout-reversal.json; step 3: test_data/TD-TC-022579.step3.timeout-reversal.json; step 4: test_data/TD-TC-022579.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022580 |  | PASS | step 1: test_data/TD-TC-022580.step1.purchase.json; step 2: test_data/TD-TC-022580.step2.reversal.json; step 3: test_data/TD-TC-022580.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022581 |  | PASS | step 1: test_data/TD-TC-022581.step1.purchase.json; step 2: test_data/TD-TC-022581.step2.timeout-reversal.json; step 3: test_data/TD-TC-022581.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022582 |  | PASS | step 1: test_data/TD-TC-022582.step1.purchase.json; step 2: test_data/TD-TC-022582.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022584 |  | PASS | test_data/TD-TC-022584.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022585 |  | PASS | test_data/TD-TC-022585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022587 |  | PASS | test_data/TD-TC-022587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022446 |  | PASS | test_data/TD-TC-022446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022447 |  | PASS | test_data/TD-TC-022447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022449 |  | PASS | test_data/TD-TC-022449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022450 |  | PASS | test_data/TD-TC-022450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022451 |  | PASS | test_data/TD-TC-022451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022453 |  | PASS | test_data/TD-TC-022453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022454 |  | PASS | test_data/TD-TC-022454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022458 |  | PASS | test_data/TD-TC-022458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022459 |  | PASS | test_data/TD-TC-022459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022460 |  | PASS | test_data/TD-TC-022460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022461 |  | PASS | test_data/TD-TC-022461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022462 |  | PASS | test_data/TD-TC-022462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022464 |  | PASS | test_data/TD-TC-022464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022465 |  | PASS | test_data/TD-TC-022465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022466 |  | PASS | step 1: test_data/TD-TC-022466.step1.purchase.json; step 2: test_data/TD-TC-022466.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022467 |  | PASS | step 1: test_data/TD-TC-022467.step1.purchase.json; step 2: test_data/TD-TC-022467.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022468 |  | PASS | step 1: test_data/TD-TC-022468.step1.purchase.json; step 2: test_data/TD-TC-022468.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022469 |  | PASS | step 1: test_data/TD-TC-022469.step1.purchase.json; step 2: test_data/TD-TC-022469.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022470 |  | PASS | step 1: test_data/TD-TC-022470.step1.purchase.json; step 2: test_data/TD-TC-022470.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022471 |  | PASS | step 1: test_data/TD-TC-022471.step1.purchase.json; step 2: test_data/TD-TC-022471.step2.timeout-reversal.json; step 3: test_data/TD-TC-022471.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022472 |  | PASS | step 1: test_data/TD-TC-022472.step1.purchase.json; step 2: test_data/TD-TC-022472.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022473 |  | PASS | step 1: test_data/TD-TC-022473.step1.purchase.json; step 2: test_data/TD-TC-022473.step2.timeout-reversal.json; step 3: test_data/TD-TC-022473.step3.timeout-reversal.json; step 4: test_data/TD-TC-022473.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022474 |  | PASS | step 1: test_data/TD-TC-022474.step1.purchase.json; step 2: test_data/TD-TC-022474.step2.reversal.json; step 3: test_data/TD-TC-022474.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022475 |  | PASS | step 1: test_data/TD-TC-022475.step1.purchase.json; step 2: test_data/TD-TC-022475.step2.timeout-reversal.json; step 3: test_data/TD-TC-022475.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022476 |  | PASS | step 1: test_data/TD-TC-022476.step1.purchase.json; step 2: test_data/TD-TC-022476.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022479 |  | PASS | test_data/TD-TC-022479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022481 |  | PASS | test_data/TD-TC-022481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022482 |  | PASS | test_data/TD-TC-022482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022483 |  | PASS | test_data/TD-TC-022483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022484 |  | PASS | test_data/TD-TC-022484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022485 |  | PASS | test_data/TD-TC-022485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022486 |  | PASS | test_data/TD-TC-022486.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022520 |  | PASS | test_data/TD-TC-022520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022521 |  | PASS | test_data/TD-TC-022521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022523 |  | PASS | test_data/TD-TC-022523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022524 |  | PASS | test_data/TD-TC-022524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022525 |  | PASS | test_data/TD-TC-022525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022527 |  | PASS | test_data/TD-TC-022527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022528 |  | PASS | test_data/TD-TC-022528.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022532 |  | PASS | test_data/TD-TC-022532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022533 |  | PASS | test_data/TD-TC-022533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022534 |  | PASS | test_data/TD-TC-022534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022535 |  | PASS | test_data/TD-TC-022535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022537 |  | PASS | test_data/TD-TC-022537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022538 |  | PASS | step 1: test_data/TD-TC-022538.step1.purchase.json; step 2: test_data/TD-TC-022538.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022539 |  | PASS | step 1: test_data/TD-TC-022539.step1.purchase.json; step 2: test_data/TD-TC-022539.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022540 |  | PASS | step 1: test_data/TD-TC-022540.step1.purchase.json; step 2: test_data/TD-TC-022540.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022541 |  | PASS | step 1: test_data/TD-TC-022541.step1.purchase.json; step 2: test_data/TD-TC-022541.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022542 |  | PASS | step 1: test_data/TD-TC-022542.step1.purchase.json; step 2: test_data/TD-TC-022542.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022543 |  | PASS | step 1: test_data/TD-TC-022543.step1.purchase.json; step 2: test_data/TD-TC-022543.step2.timeout-reversal.json; step 3: test_data/TD-TC-022543.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022544 |  | PASS | step 1: test_data/TD-TC-022544.step1.purchase.json; step 2: test_data/TD-TC-022544.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022545 |  | PASS | step 1: test_data/TD-TC-022545.step1.purchase.json; step 2: test_data/TD-TC-022545.step2.timeout-reversal.json; step 3: test_data/TD-TC-022545.step3.timeout-reversal.json; step 4: test_data/TD-TC-022545.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022546 |  | PASS | step 1: test_data/TD-TC-022546.step1.purchase.json; step 2: test_data/TD-TC-022546.step2.reversal.json; step 3: test_data/TD-TC-022546.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022547 |  | PASS | step 1: test_data/TD-TC-022547.step1.purchase.json; step 2: test_data/TD-TC-022547.step2.timeout-reversal.json; step 3: test_data/TD-TC-022547.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022548 |  | PASS | step 1: test_data/TD-TC-022548.step1.purchase.json; step 2: test_data/TD-TC-022548.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022550 |  | PASS | test_data/TD-TC-022550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022551 |  | PASS | test_data/TD-TC-022551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-022553 |  | PASS | test_data/TD-TC-022553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022594 |  | PASS | test_data/TD-TC-022594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022595 |  | PASS | test_data/TD-TC-022595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022596 |  | PASS | step 1: test_data/TD-TC-022596.step1.return.json; step 2: test_data/TD-TC-022596.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022597 |  | PASS | step 1: test_data/TD-TC-022597.step1.return.json; step 2: test_data/TD-TC-022597.step2.void-return.json; step 3: test_data/TD-TC-022597.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022598 |  | PASS | step 1: test_data/TD-TC-022598.step1.return.json; step 2: test_data/TD-TC-022598.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022599 |  | PASS | test_data/TD-TC-022599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022606 |  | PASS | test_data/TD-TC-022606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022607 |  | PASS | test_data/TD-TC-022607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022608 |  | PASS | step 1: test_data/TD-TC-022608.step1.return.json; step 2: test_data/TD-TC-022608.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022609 |  | PASS | step 1: test_data/TD-TC-022609.step1.return.json; step 2: test_data/TD-TC-022609.step2.void-return.json; step 3: test_data/TD-TC-022609.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022610 |  | PASS | step 1: test_data/TD-TC-022610.step1.return.json; step 2: test_data/TD-TC-022610.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022611 |  | PASS | test_data/TD-TC-022611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022628 |  | PASS | test_data/TD-TC-022628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-022588 |  | PASS | test_data/TD-TC-022588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-022589 |  | PASS | test_data/TD-TC-022589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-022590 |  | PASS | step 1: test_data/TD-TC-022590.step1.return.json; step 2: test_data/TD-TC-022590.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-022591 |  | PASS | step 1: test_data/TD-TC-022591.step1.return.json; step 2: test_data/TD-TC-022591.step2.void-return.json; step 3: test_data/TD-TC-022591.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-022592 |  | PASS | step 1: test_data/TD-TC-022592.step1.return.json; step 2: test_data/TD-TC-022592.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL | business_scenario | request | TC-022600 |  | PASS | test_data/TD-TC-022600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL | business_scenario | request | TC-022601 |  | PASS | test_data/TD-TC-022601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL | business_scenario | request | TC-022602 |  | PASS | step 1: test_data/TD-TC-022602.step1.return.json; step 2: test_data/TD-TC-022602.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL | business_scenario | request | TC-022603 |  | PASS | step 1: test_data/TD-TC-022603.step1.return.json; step 2: test_data/TD-TC-022603.step2.void-return.json; step 3: test_data/TD-TC-022603.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL | business_scenario | request | TC-022604 |  | PASS | step 1: test_data/TD-TC-022604.step1.return.json; step 2: test_data/TD-TC-022604.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL | business_scenario | request | TC-022605 |  | PASS | test_data/TD-TC-022605.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3983ED2B | BUYPASS ATL105 ACS Direct EBT | TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-3983ED2B — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 ACS Direct EBT
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022616** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022616.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022617** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022617.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022618** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022618.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022618.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022618.step2.totals.json`
  - **TC-022619** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe — TC-022619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022619.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022624** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022624.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022625** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022625.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022626** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022626.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022626.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022626.step2.totals.json`
  - **TC-022627** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-022627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022627.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022612** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe — TC-022612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022612.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022613** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe — TC-022613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022613.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022614** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe — TC-022614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022614.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022614.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022614.step2.totals.json`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022620** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed — TC-022620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022620.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022621** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed — TC-022621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022622** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed — TC-022622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022622.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-022622.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022622.step2.totals.json`
  - **TC-022623** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed — TC-022623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022623.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022487** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022487.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022488** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022488.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022490** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022490.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022491** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022491.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022492** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022492.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022494** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022494.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022495** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022495.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022499** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022499.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022500** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022500.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022501** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022501.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022502** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022502.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022504** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022504.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022504.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022504.step2.reversal.json`
  - **TC-022505** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022505.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022505.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022505.step2.timeout-reversal.json`
  - **TC-022506** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022506.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022506.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022506.step2.void.json`
  - **TC-022507** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022507.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022507.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022507.step2.timeout-reversal.json`
  - **TC-022508** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022508.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022508.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022508.step2.split-tender.json`
  - **TC-022509** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022509.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022509.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022509.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022509.step3.purchase.json`
  - **TC-022510** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022510.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022510.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022510.step2.timeout-reversal.json`
  - **TC-022511** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022511.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022511.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022511.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022511.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022511.step4.timeout-reversal.json`
  - **TC-022512** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022512.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022512.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022512.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022512.step3.totals.json`
  - **TC-022513** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022513.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022513.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022513.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022513.step3.totals.json`
  - **TC-022514** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022514.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022514.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022514.step2.totals.json`
  - **TC-022516** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022516.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022517** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022517.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022519** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe — TC-022519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022519.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022554** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022554.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022555** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022555.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022557** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022557.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022558** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022558.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022559** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022559.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022561** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022561.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022562** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022562.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022566** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022566.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022567** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022567.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022568** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022568.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022569** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022569.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022571** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022571.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022572** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022572.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022572.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022572.step2.reversal.json`
  - **TC-022573** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022573.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022573.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022573.step2.timeout-reversal.json`
  - **TC-022574** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022574.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022574.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022574.step2.void.json`
  - **TC-022575** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022575.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022575.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022575.step2.timeout-reversal.json`
  - **TC-022576** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022576.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022576.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022576.step2.split-tender.json`
  - **TC-022577** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022577.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022577.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022577.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022577.step3.purchase.json`
  - **TC-022578** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022578.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022578.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022578.step2.timeout-reversal.json`
  - **TC-022579** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022579.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022579.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022579.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022579.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022579.step4.timeout-reversal.json`
  - **TC-022580** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022580.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022580.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022580.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022580.step3.totals.json`
  - **TC-022581** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022581.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022581.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022581.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022581.step3.totals.json`
  - **TC-022582** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022582.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022582.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022582.step2.totals.json`
  - **TC-022584** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022584.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022585** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022585.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022587** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-022587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022587.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022446** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022446.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022447** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022447.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022449** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022449.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022450** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022450.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022451** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022451.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022453** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022453.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022454** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022454.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022458** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022458.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022459** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022459.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022460** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022460.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022461** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022461.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022462** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022462.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022464** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022464.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022465** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022465.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022466** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022466.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022466.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022466.step2.reversal.json`
  - **TC-022467** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022467.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022467.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022467.step2.timeout-reversal.json`
  - **TC-022468** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022468.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022468.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022468.step2.void.json`
  - **TC-022469** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022469.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022469.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022469.step2.timeout-reversal.json`
  - **TC-022470** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022470.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022470.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022470.step2.split-tender.json`
  - **TC-022471** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022471.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022471.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022471.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022471.step3.purchase.json`
  - **TC-022472** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022472.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022472.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022472.step2.timeout-reversal.json`
  - **TC-022473** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022473.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022473.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022473.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022473.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022473.step4.timeout-reversal.json`
  - **TC-022474** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022474.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022474.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022474.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022474.step3.totals.json`
  - **TC-022475** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022475.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022475.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022475.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022475.step3.totals.json`
  - **TC-022476** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022476.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022476.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022476.step2.totals.json`
  - **TC-022479** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022479.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022481** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022481.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022482** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022482.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022483** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022483.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022484** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022484.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022485** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022485.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022486** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe — TC-022486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022486.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022520** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022520.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022521** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022521.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022523** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022523.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022524** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022524.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022525** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022525.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022527** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022527.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022528** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022528.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022532** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022532.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022533** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022533.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022534** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022534.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022535** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022535.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022537** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022537.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022538** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022538.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022538.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022538.step2.reversal.json`
  - **TC-022539** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022539.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022539.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022539.step2.timeout-reversal.json`
  - **TC-022540** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022540.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022540.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022540.step2.void.json`
  - **TC-022541** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022541.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022541.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022541.step2.timeout-reversal.json`
  - **TC-022542** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022542.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022542.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022542.step2.split-tender.json`
  - **TC-022543** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022543.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022543.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022543.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022543.step3.purchase.json`
  - **TC-022544** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022544.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022544.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022544.step2.timeout-reversal.json`
  - **TC-022545** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022545.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022545.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022545.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022545.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022545.step4.timeout-reversal.json`
  - **TC-022546** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022546.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022546.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022546.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022546.step3.totals.json`
  - **TC-022547** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022547.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022547.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022547.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022547.step3.totals.json`
  - **TC-022548** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022548.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022548.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022548.step2.totals.json`
  - **TC-022550** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022550.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022551** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022551.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022553** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed — TC-022553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022553.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022594** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe — TC-022594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022594.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022595** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe — TC-022595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022595.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022596** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe — TC-022596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022596.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022596.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022596.step2.void-return.json`
  - **TC-022597** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe — TC-022597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022597.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022597.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022597.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022597.step3.totals.json`
  - **TC-022598** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe — TC-022598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022598.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022598.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022598.step2.totals.json`
  - **TC-022599** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe — TC-022599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022599.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022606** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022606.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022607** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022607.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022608** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022608.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022608.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022608.step2.void-return.json`
  - **TC-022609** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022609.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022609.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022609.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022609.step3.totals.json`
  - **TC-022610** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022610.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022610.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022610.step2.totals.json`
  - **TC-022611** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022611.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022628** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device — TC-022628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022628.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022588** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe — TC-022588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022588.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022589** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe — TC-022589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022589.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022590** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe — TC-022590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022590.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022590.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022590.step2.void-return.json`
  - **TC-022591** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe — TC-022591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022591.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022591.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022591.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022591.step3.totals.json`
  - **TC-022592** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe — TC-022592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022592.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022592.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022592.step2.totals.json`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022600** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed — TC-022600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022600.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022601** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed — TC-022601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022601.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022602** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed — TC-022602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022602.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022602.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022602.step2.void-return.json`
  - **TC-022603** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed — TC-022603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022603.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022603.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022603.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022603.step3.totals.json`
  - **TC-022604** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed — TC-022604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022604.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022604.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022604.step2.totals.json`
  - **TC-022605** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed — TC-022605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022605.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_DIRECT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS Direct EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
